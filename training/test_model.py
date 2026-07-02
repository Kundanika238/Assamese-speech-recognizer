import torch
import soundfile as sf

from transformers import WhisperProcessor
from transformers import WhisperForConditionalGeneration

print("Loading model...")

model_path = r"D:\Whisper_Translator_New\training\whisper-assamese"

processor = WhisperProcessor.from_pretrained(model_path)
model = WhisperForConditionalGeneration.from_pretrained(model_path)

print("Model loaded!")

audio_path = input("Enter WAV file path: ")

audio, sr = sf.read(audio_path)

inputs = processor(
    audio,
    sampling_rate=sr,
    return_tensors="pt"
)

with torch.no_grad():
    predicted_ids = model.generate(inputs.input_features)

text = processor.batch_decode(
    predicted_ids,
    skip_special_tokens=True
)[0]

print("\nPrediction:")
print(text)