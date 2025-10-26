import json
import random
from sklearn.model_selection import train_test_split
import pandas as pd
from datasets import Dataset
from transformers import AutoTokenizer
from transformers import create_optimizer, AdamWeightDecay
from transformers import TFAutoModelForSeq2SeqLM
from transformers import DataCollatorForSeq2Seq
import tensorflow as tf

# --- [ Device Configuration ] ---
# Determine if a GPU is available
use_gpu = tf.config.list_physical_devices('GPU')
device = '/GPU:0' if use_gpu else '/CPU:0' #Set gpu or cpu to default
print("Using device:", device)

# Enable memory growth if using GPU
if use_gpu:
    gpus = tf.config.list_physical_devices('GPU')
    try:
        for gpu in gpus:
            tf.config.experimental.set_memory_growth(gpu, True)
        logical_gpus = tf.config.list_logical_devices('GPU')
        print(len(gpus), "Physical GPUs,", len(logical_gpus), "Logical GPUs")
    except RuntimeError as e:
        print(e)

# --- [ Settings ] ---
file_path = 'cleaned_texas_leg_data.json'  # Replace with your file path
ratio = 0.2  # Size of the test dataset
random_seed = 42  # For reproducibility
source_text_col = "enrolled_text"  # Replace with the column name that has your main bill text
target_text_col = "summary_text"  # Replace with the column name that has your summary
max_length_source = 512
max_length_target = 128

# --- [ Functions ] ---
def load_data(file_path):
    """Loads JSON data from a file."""
    with open(file_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    return data

def create_dataframe(data, source_text_col, target_text_col):
    """Creates a Pandas DataFrame from the loaded JSON data."""
    df = pd.DataFrame(data)
    df = df[[source_text_col, target_text_col]]  # Subset to needed columns
    df.rename(columns={'source_text': 'source_text', 'target_text': 'target_text'}, inplace=True)
    return df

def create_datasets(train_df, test_df):
    """Create huggingface datasets from pandas dataframe objects"""
    train_dataset = Dataset.from_pandas(train_df)
    test_dataset = Dataset.from_pandas(test_df)
    return train_dataset, test_dataset

# --- [ Load and Prepare Data ] ---
data = load_data(file_path)
df = create_dataframe(data, source_text_col, target_text_col)
train_df, test_df = train_test_split(df, test_size=ratio, random_state=random_seed)
train_dataset, test_dataset = create_datasets(train_df, test_df)

print(train_dataset)
print(test_dataset)

# --- [ Tokenizer and Preprocessing ] ---
tokenizer = AutoTokenizer.from_pretrained('t5-small')
prefix = "summarize: "

def preprocess_function(examples):
    inputs = [prefix + doc for doc in examples["source_text"]]
    model_inputs = tokenizer(inputs, max_length=max_length_source, truncation=True)

    with tokenizer.as_target_tokenizer():
        labels = tokenizer(examples["target_text"], max_length=max_length_target, truncation=True)

    model_inputs["labels"] = labels["input_ids"]
    return model_inputs

# Combine train and test data for consistent tokenization
billsum = Dataset.from_dict({
    "source_text": train_df["source_text"].tolist() + test_df["source_text"].tolist(),
    "target_text": train_df["target_text"].tolist() + test_df["target_text"].tolist()
})

tokenized_billsum = billsum.map(preprocess_function, batched=True)

# Split tokenized data into train and test datasets
train_dataset = tokenized_billsum.select(range(len(train_df)))
test_dataset = tokenized_billsum.select(range(len(train_df), len(billsum)))

# --- [ Data Collator ] ---
data_collator = DataCollatorForSeq2Seq(tokenizer=tokenizer, model=None, return_tensors="tf")

# --- [ TF Dataset Creation ] ---
batch_size = 8
tf_train_set = train_dataset.to_tf_dataset(
    columns=["attention_mask", "input_ids", "labels"],
    shuffle=True,
    batch_size=batch_size,
    collate_fn=data_collator,
).prefetch(tf.data.AUTOTUNE)
tf_test_set = test_dataset.to_tf_dataset(
    columns=["attention_mask", "input_ids", "labels"],
    shuffle=False,
    batch_size=batch_size,
    collate_fn=data_collator,
).prefetch(tf.data.AUTOTUNE)

# --- [ Model, Optimizer, and Training ] ---
optimizer = AdamWeightDecay(learning_rate=2e-5, weight_decay_rate=0.01)

with tf.device(device):  # Use GPU if available, otherwise CPU
    model = TFAutoModelForSeq2SeqLM.from_pretrained("t5-small")
    model.compile(optimizer=optimizer)
    model.fit(x=tf_train_set, validation_data=tf_test_set, epochs=3)