# Assamese Speech Recognition using Fine-Tuned Whisper

## Overview
This project is a speech recognition system developed using OpenAI's Whisper model and fine-tuned on a custom Assamese dataset.

The system can recognize 10 Assamese words spoken by a user through audio upload or microphone recording.

## Features
- Assamese speech recognition
- Fine-tuned Whisper model
- Audio file upload
- Browser microphone recording
- Real-time prediction display
- Flask-based web interface

## Dataset
Custom Assamese dataset containing:

| Word |
|--------|
| aha |
| bhal |
| bidyaloy |
| bondhu |
| dhonyobad |
| ghor |
| jao |
| khao |
| nomoskar |
| pani |

- 10 recordings per word
- Total: 100+ audio samples

## Technologies Used
- Python
- Flask
- OpenAI Whisper
- HTML
- CSS
- JavaScript

## Project Structure

```
app.py
assamese_dataset/
static/
templates/
training/
```

## How to Run

1. Clone the repository

```bash
git clone https://github.com/Kundanika238/Assamese-speech-recognizer.git
```

2. Install dependencies

```bash
pip install -r requirements.txt
```

3. Run Flask app

```bash
python app.py
```

## Future Improvements

- Larger Assamese vocabulary
- Sentence recognition
- Real-time streaming speech recognition
- Assamese-to-English translation
- Speaker-independent recognition
