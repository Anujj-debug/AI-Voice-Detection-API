AI Voice Detection API

A Dockerized FastAPI-based service that analyzes audio input and determines whether the voice is human or AI-generated, along with a confidence score and explanation.

This project focuses on end-to-end system design: audio ingestion, preprocessing, ML inference, API security, and containerized deployment.

🚀 Features

Accepts MP3 audio encoded as Base64

Converts audio to 16kHz mono waveform

Uses Wav2Vec2 (HuggingFace) for feature extraction

Classifies audio as HUMAN or AI_GENERATED

Returns:

classification

confidence score

explanation

processing time

Secured using API key authentication

Fully Dockerized for reproducible deployment

Interactive Swagger UI

🧠 Why Base64 Audio?

HTTP APIs cannot reliably transmit raw binary audio.
Base64 encoding allows audio to be safely sent inside JSON requests.

In real-world applications:

Web clients encode audio before upload

Mobile apps do this automatically

Base64 is common for ML inference APIs

🏗️ Architecture Overview
Client
  ↓ (Base64 MP3)
FastAPI (/detect)
  ↓
Audio Processor (ffmpeg + librosa)
  ↓
Waveform (16kHz mono)
  ↓
Wav2Vec2 Model (Torch)
  ↓
AI Probability
  ↓
Classifier + Explanation
  ↓
JSON Response

📦 Tech Stack

Python 3.10

FastAPI

Uvicorn

PyTorch

HuggingFace Transformers

Librosa

FFmpeg

Docker

🔐 API Authentication

Every request requires an API key:

Header: x-api-key
Value : supersecretkey123


(Stored in .env and validated via dependency injection.)

▶️ Running with Docker
1. Build the image
docker build -t ai-voice-detection-api .

2. Run the container
docker run -p 8000:8000 ai-voice-detection-api


The API will be available at:

http://localhost:8000

📚 Swagger UI

Open in browser:

http://localhost:8000/docs


You can test the /detect endpoint directly from the UI.

📥 Preparing Audio (Base64)
Convert MP3 to Base64 (Windows)
certutil -encode sample.mp3 audio.b64


Then remove line breaks:

type audio.b64 | findstr /v CERTIFICATE > audio_clean.txt


Copy the content of audio_clean.txt.

🔍 API Usage
Endpoint
POST /detect

Headers
{
  "Content-Type": "application/json",
  "x-api-key": "supersecretkey123"
}

Request Body
{
  "audio_base64": "PASTE_BASE64_STRING_HERE"
}

Example Response
{
  "classification": "HUMAN",
  "confidence": 0.48,
  "explanation": "The audio contains mixed characteristics with no strong indicators of synthetic speech, resulting in a low-confidence classification.",
  "processing_time_sec": 21.376
}

⚠️ Interpretation of Confidence

Confidence represents model certainty, not correctness

Low confidence is expected for:

short audio

mixed characteristics

real human speech with clean recording

The system does not fake certainty

This is an honest ML system, not a hardcoded classifier.

🧪 Limitations

Model is not fine-tuned specifically for AI voice detection

CPU-only inference (slower than GPU)

Designed for demonstration & architecture, not production-scale accuracy

No training pipeline included

📈 Possible Improvements

Fine-tune model on labeled AI voice datasets

Add direct file upload endpoint

Use GPU-enabled Docker image

Batch inference support

Caching model weights

✅ Project Status

✔ Fully working
✔ Dockerized
✔ API secured
✔ End-to-end tested