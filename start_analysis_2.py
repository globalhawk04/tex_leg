import os
import json
import random
from sklearn.model_selection import train_test_split
import pandas as pd
from datasets import Dataset
from transformers import AutoTokenizer
from transformers import create_optimizer, AdamWeightDecay
from transformers import TFAutoModelForSeq2SeqLM
from transformers import DataCollatorForSeq2Seq
#from transformers import pipeline #Remove pipeline
#from rouge_score import rouge_scorer # Remove rouge scorer
#from bert_score import score # Remove Bert Score
from sklearn.metrics.pairwise import cosine_similarity 
from sklearn.feature_extraction.text import TfidfVectorizer 
import tensorflow as tf  # Import TensorFlow
import torch  # Import PyTorch

# --- [ Device Configuration ] ---
use_gpu = tf.config.list_physical_devices('GPU')
device = '/GPU:0' if use_gpu else '/CPU:0'
print("Using device:", device)

if use_gpu:
    gpus = tf.config.list_physical_devices('GPU')
    try:
        for gpu in gpus:
            tf.config.experimental.set_memory_growth(gpu, True)
        logical_gpus = tf.config.list_logical_devices('GPU')
        print(len(gpus), "Physical GPUs,", len(logical_gpus), "Logical GPUs")
    except RuntimeError as e:
        print(e)

# ----- [ Settings ] -----
file_path = 'cleaned_texas_leg_data.json'  # Replace with your file path
ratio = 0.2  # Size of the test dataset
random_seed = 42  # For reproducibility
source_text_col = "enrolled_text"  # Replace with the column name that has your main bill text
target_text_col = "summary_text"  # Replace with the column name that has your summary
prefix = "summarize: "  # Set prefix
model_name = "t5-small"  # The model you have used to fit the data
output_dir = "./t5_small_texas_bills"  # Directory to save the fine-tuned model
checkpoint_dir = "./t5_small_checkpoints"  # Directory to save training checkpoints
similarity_threshold = 0.9  # Threshold for duplicate sentence removal
max_length_source = 256  #Reduce maximum length to prevent OOM, also please ensure this change has also occured during model training
max_length_target = 128

# --- [ Helper Functions ] -----
def load_data(file_path):
    """Loads JSON data from a file."""
    with open(file_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    return data

def create_dataframe(data, source_text_col, target_text_col):
    """Creates a Pandas DataFrame from the loaded JSON data."""
    df = pd.DataFrame(data)
    df = df[[source_text_col, target_text_col]]  # subset to only the needed columns
    df.rename(columns={source_text_col: 'source_text', target_text_col: 'target_text'}, inplace=True)  # rename to default
    return df

def remove_duplicate_sentences(text, similarity_threshold=0.9):
    """Removes duplicate sentences from a single text document."""
    sentences = text.split('.')  # Split into sentences
    sentences = [s.strip() for s in sentences if s.strip()]  # remove leading/trailing spaces and empty strings

    vectorizer = TfidfVectorizer()
    tfidf_matrix = vectorizer.fit_transform(sentences)

    similarity_matrix = cosine_similarity(tfidf_matrix)

    to_remove = set()  # Keep track of indices to remove

    for i in range(len(sentences)):
        for j in range(i + 1, len(sentences)):  # Only compare with subsequent sentences
            if similarity_matrix[i, j] > similarity_threshold:
                to_remove.add(j)  # Mark the later sentence for removal

    # Reconstruct the list, excluding duplicates
    cleaned_sentences = [sentences[i] for i in range(len(sentences)) if i not in to_remove]
    return '. '.join(cleaned_sentences)

def create_datasets(train_df, test_df):
    """Create huggingface datasets from pandas dataframe objects"""
    train_dataset = Dataset.from_pandas(train_df)
    test_dataset = Dataset.from_pandas(test_df)
    return train_dataset, test_dataset

def preprocess_function(examples, tokenizer, prefix):
    inputs = [prefix + doc for doc in examples["source_text"]]  # changed to source_text
    model_inputs = tokenizer(inputs, max_length=max_length_source, truncation=True)

    with tokenizer.as_target_tokenizer():
        labels = tokenizer(examples["target_text"], max_length=max_length_target, truncation=True)  # changed to target_text

    model_inputs["labels"] = labels["input_ids"]
    return model_inputs

#def evaluate_summarization(test_data, model_name, text_column="source_text", summary_column="target_text"): #Remove this function as it trips errors
#    """ #Remove it to ensure there are no errors relating to evaluation
#    Evaluates summarization performance using ROUGE and BERTScore.
#    """
    # 1. Load the summarization pipeline
#   summarizer = pipeline("summarization", model=model_name, device=0 if torch.cuda.is_available() else -1)  # Specify device

    # 2. Prepare ROUGE Scorer
#    rouge_scorer_obj = rouge_scorer.RougeScorer(['rouge1', 'rouge2', 'rougeL'], use_stemmer=True)

    # Set the score objects to zero
#    total_rouge1 = 0
#    total_rouge2 = 0
#    total_rougeL = 0
#    total_bertscore = 0
#    num_examples = len(test_data)

    # 3. Iterate, Run and Evaluate
#    for example in test_data:
#        try:
            # 3A. Extract Document & Summary, apply
#            original_text = example[text_column]  # Access text from column
#            reference_summary = example[summary_column]  # Access text from column

            # 3B. Execute model
#            generated_summary = summarizer(original_text, max_length=150, min_length=30, do_sample=False)[0]['summary_text']

            # 3C. Get Rouge score
#            rouge_scores = rouge_scorer_obj.score(reference_summary, generated_summary)
#            total_rouge1 += rouge_scores["rouge1"].fmeasure
#            total_rouge2 += rouge_scores["rouge2"].fmeasure
#            total_rougeL += rouge_scores["rougeL"].fmeasure

            # 3D. Get Bert Score
#            P, R, F1 = score([generated_summary], [reference_summary], lang="en", verbose=False, device='cuda' if torch.cuda.is_available() else 'cpu')  # Specify device

#            bertscore = F1.item()

#            total_bertscore += bertscore
#        except Exception as e:
#            num_examples += -1  # Decrement if there is an error
#            print(f"There was an error with calculating on a file, please review, and try again: {e}")

    # Create the report object
#    avg_rouge1 = total_rouge1 / num_examples
#    avg_rouge2 = total_rouge2 / num_examples
#    avg_rougeL = total_rougeL / num_examples
#    avg_bertscore = total_bertscore / num_examples

    # Display information about the model being tested, and the results
#    print("Results for model located at:" + model_name)
#    metrics = {
#        "rouge1": avg_rouge1,
#        "rouge2": avg_rouge2,
#        "rougeL": avg_rougeL,
#        "bertscore": avg_bertscore
#    }

#    print(metrics)  # Print average metric results
#    return metrics

# ----- [ Loading and Preprocessing ] -----
data = load_data(file_path)

df = create_dataframe(data, source_text_col, target_text_col)

# Apply sentence deduplication *before* train/test split
print("Removing duplicate sentences...")
df["source_text"] = df["source_text"].apply(remove_duplicate_sentences)
df["target_text"] = df["target_text"].apply(remove_duplicate_sentences)
print("Duplicate sentences removed.")

train_df, test_df = train_test_split(df, test_size=ratio, random_state=random_seed)

# Load tokenizer
tokenizer = AutoTokenizer.from_pretrained(model_name)

billsum = Dataset.from_dict({
    "source_text": train_df["source_text"].tolist() + test_df["source_text"].tolist(),
    "target_text": train_df["target_text"].tolist() + test_df["target_text"].tolist()
})

# Tokenize, batch and prepend "summarize:
tokenized_billsum = billsum.map(preprocess_function, batched=True, fn_kwargs={"tokenizer": tokenizer, "prefix": prefix})

# Split data for training and testing
train_dataset = tokenized_billsum.select(range(len(train_df)))
test_dataset = tokenized_billsum.select(range(len(train_df), len(billsum)))

# ---- [ TF Setup: Model, Optimizer, Data Collator ] -----
# Load the actual Model
with tf.device(device):  # Explicitly use the GPU
    model = TFAutoModelForSeq2SeqLM.from_pretrained(model_name)

data_collator = DataCollatorForSeq2Seq(tokenizer=tokenizer, model=model, return_tensors="tf")

with tf.device(device):  # Explicitly use the GPU
    optimizer = AdamWeightDecay(learning_rate=2e-5, weight_decay_rate=0.01)

# -- [ Training Parameters ] --
num_epochs = 1
batch_size = 8 #Reduce

# --- [ Convert into Tensorflow Format ] -----
tf_train_set = train_dataset.to_tf_dataset(  # Use train_dataset
    columns=["attention_mask", "input_ids", "labels"],
    shuffle=True,
    batch_size=batch_size,
    collate_fn=data_collator,
).prefetch(tf.data.AUTOTUNE)

tf_test_set = test_dataset.to_tf_dataset(  # Use test_dataset
    columns=["attention_mask", "input_ids", "labels"],
    shuffle=False,
    batch_size=batch_size,
    collate_fn=data_collator,
).prefetch(tf.data.AUTOTUNE)

# ----- [ Checkpointing and Saving Model ] -----
#from tensorflow.keras.callbacks import ModelCheckpoint #Removed

# Create the checkpoint directory if it doesn't exist
#if not os.path.exists(checkpoint_dir):  #Remove
#    os.makedirs(checkpoint_dir) #Remove

# ModelCheckpoint callback
#checkpoint_callback = ModelCheckpoint( #Remove
#    filepath=os.path.join(checkpoint_dir, "cp-{epoch:04d}.ckpt"), #Remove
#    save_weights_only=True, #Remove
#    save_freq="epoch", #Remove
#    verbose=1, #Remove
#) #Remove

# Compile the model
with tf.device(device):  # Explicitly use the GPU
    model.compile(optimizer=optimizer)

# Fit is where the training actually happens
with tf.device(device):  # Explicitly use the GPU
    history = model.fit(
        x=tf_train_set,
        validation_data=tf_test_set,
        epochs=num_epochs,
    ) #remove the checkpoint callback

# Save the best model
print(f"Saving model to {output_dir}")
model.save_pretrained(output_dir, saved_model=True)
tokenizer.save_pretrained(output_dir)