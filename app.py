from flask import Flask, render_template, request
import torch
import soundfile as sf
import whisper

from transformers import WhisperProcessor
from transformers import WhisperForConditionalGeneration

app = Flask(__name__)

print("Loading model...")

MODEL_PATH = r"D:\Whisper_Translator_New\training\whisper-assamese"

processor = WhisperProcessor.from_pretrained(MODEL_PATH)
model = WhisperForConditionalGeneration.from_pretrained(MODEL_PATH)

print("Model loaded!")


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    if "audio" not in request.files:
        return render_template(
            "index.html",
            prediction="No file selected"
        )

    file = request.files["audio"]

    temp_file = "uploaded.webm"
    file.save(temp_file)

    audio = whisper.load_audio(temp_file)

    inputs = processor(
    audio,
    sampling_rate=16000,
    return_tensors="pt"
    )

    with torch.no_grad():
        predicted_ids = model.generate(
            inputs.input_features
        )

    prediction = processor.batch_decode(
        predicted_ids,
        skip_special_tokens=True
    )[0]

    return render_template(
        "index.html",
        prediction=prediction
    )


if __name__ == "__main__":
    app.run(debug=True)