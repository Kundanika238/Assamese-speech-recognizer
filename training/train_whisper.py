import os
import pandas as pd
import soundfile as sf
import torch

from datasets import Dataset
from transformers import (
    WhisperProcessor,
    WhisperForConditionalGeneration,
    Seq2SeqTrainer,
    Seq2SeqTrainingArguments,
)

print("Loading CSV...")

csv_path = r"D:\Whisper_Translator_New\assamese_dataset\dataset.csv"
base_path = r"D:\Whisper_Translator_New\assamese_dataset"

df = pd.read_csv(csv_path)

print("Loading Whisper...")

processor = WhisperProcessor.from_pretrained("openai/whisper-small")
model = WhisperForConditionalGeneration.from_pretrained("openai/whisper-small")

print("Reading audio files...")

data = []

for _, row in df.iterrows():
    audio_path = os.path.join(base_path, row["audio"])

    audio_array, sr = sf.read(audio_path)

    input_features = processor.feature_extractor(
        audio_array,
        sampling_rate=sr
    ).input_features[0]

    labels = processor.tokenizer(
        row["text"]
    ).input_ids

    data.append({
        "input_features": input_features,
        "labels": labels
    })

dataset = Dataset.from_list(data)

print("Dataset ready!")

def collate_fn(features):
    import torch

    input_features = torch.tensor(
        [f["input_features"] for f in features],
        dtype=torch.float32
    )

    max_len = max(len(f["labels"]) for f in features)

    labels = []
    for f in features:
        label = f["labels"]
        label = label + [-100] * (max_len - len(label))
        labels.append(label)

    labels = torch.tensor(labels, dtype=torch.long)

    return {
        "input_features": input_features,
        "labels": labels
    }

training_args = Seq2SeqTrainingArguments(
    output_dir="./whisper-assamese",
    per_device_train_batch_size=2,
    gradient_accumulation_steps=1,
    learning_rate=1e-5,
    warmup_steps=10,
    max_steps=100,
    logging_steps=5,
    save_steps=50,
    fp16=torch.cuda.is_available(),
    report_to="none"
)

trainer = Seq2SeqTrainer(
    model=model,
    args=training_args,
    train_dataset=dataset,
    data_collator=collate_fn
)
print("Starting training...")

trainer.train()

print("Saving model...")

model.save_pretrained("./whisper-assamese")
processor.save_pretrained("./whisper-assamese")

print("Training Complete!")