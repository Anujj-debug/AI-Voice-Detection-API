AI Voice Detection API

An API-based system that analyzes a given voice sample and determines whether it is AI-generated or human-spoken, along with a confidence score and explanation.

The system is designed as a Dockerized FastAPI service with an end-to-end audio processing and ML inference pipeline.

🔍 Problem Overview

Input: Base64-encoded MP3 audio

Output:

Classification: AI_GENERATED or HUMAN

Confidence score (0.0 – 1.0)

Explanation of the decision

Processing time

Supported languages:

English

Hindi

Tamil

Telugu

Malayalam

The system is language-agnostic and operates on acoustic characteristics rather than textual transcription.

🧠 High-Level Architecture
Client
  ↓ (Base64 MP3)
FastAPI (/detect)
  ↓
Audio Decoding (FFmpeg + Pydub)
  ↓
Waveform Normalization (16kHz mono)
  ↓
Wav2Vec2 (Pretrained Speech Model)
  ↓
AI Probability Estimation
  ↓
Classifier + Explanation
  ↓
JSON Response

🛠️ Tech Stack

Python 3.10

FastAPI

Uvicorn

PyTorch

HuggingFace Transformers

Librosa

FFmpeg

Docker

🔐 API Authentication

All requests are protected using an API key.

API Key
supersecretkey123

How Authorization Works

The API key must be passed in the request header:

x-api-key: supersecretkey123


Requests without a valid API key will be rejected.

🚀 Running the Project (Docker)
1️⃣ Build the Docker image
docker build -t ai-voice-detection-api .

2️⃣ Run the container
docker run -p 8000:8000 ai-voice-detection-api


If successful, you will see:

Uvicorn running on http://0.0.0.0:8000

📘 Swagger UI (API Testing)

Open your browser and go to:

http://localhost:8000/docs


This provides an interactive UI to test all endpoints.

🔑 Authorizing in Swagger (IMPORTANT)

Click Authorize (top-right corner)

Enter the API key:

supersecretkey123


Click Authorize

Close the dialog

Without authorization, /detect requests will fail.

🧪 Health Check
Endpoint
GET /health

Response
{
  "status": "ok"
}


This endpoint confirms that the service is running correctly.

🎧 Preparing Audio Input

The API expects Base64-encoded MP3 audio.

Convert MP3 to Base64 (Windows)
certutil -encode sample.mp3 audio.b64


Remove the first and last lines (BEGIN CERTIFICATE / END CERTIFICATE)
Remove all line breaks and copy the remaining content.

🔍 Voice Detection API
Endpoint
POST /detect

Headers
{
  "Content-Type": "application/json",
  "x-api-key": "supersecretkey123"
}

Request Body
{
  "audio_base64": "PASTE_BASE64_AUDIO_HERE"
}

Example Response
{
  "classification": "HUMAN",
  "confidence": 0.48,
  "explanation": "The audio contains mixed characteristics with no strong indicators of synthetic speech, resulting in a low-confidence classification.",
  "processing_time_sec": 21.376
}

📊 Understanding Confidence

Confidence represents model certainty, not absolute correctness

Low confidence indicates ambiguous or mixed characteristics

The system intentionally avoids hard-coded thresholds or fake certainty

This design ensures honest and explainable outputs.

🚢 Deployment Details
Docker Deployment

The application is fully containerized and deployed as a Docker image.
This ensures:

reproducibility

consistent environment

easy execution with a single command

The Docker image has been pushed to a container registry and can be pulled and run directly.

Google Cloud Deployment

The Dockerized service was also tested on Google Cloud infrastructure using a VM-based setup.

Due to the memory requirements of transformer-based speech models (Wav2Vec2 + PyTorch), free-tier serverless platforms are insufficient. A VM-based deployment was therefore used to validate cloud execution.

⚠️ Known Limitations

Model is pretrained, not fine-tuned for AI-voice detection

CPU-only inference (higher latency)

Not intended for large-scale production traffic

Accuracy depends on audio quality and duration

📌 Project Status

✔ Fully functional

✔ Dockerized

✔ API secured

✔ End-to-end tested

✔ Submission-ready

▶️ Quick Start (One-Line)
docker run -p 8000:8000 ai-voice-detection-api


Then open:

http://localhost:8000/docs
