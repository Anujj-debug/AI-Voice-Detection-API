FROM python:3.10-slim

# System dependencies
RUN apt-get update && apt-get install -y \
    ffmpeg \
    libsndfile1 \
    && rm -rf /var/lib/apt/lists/*

# Set working directory
WORKDIR /app

# Copy requirements and install
COPY requirements.txt .

# Install CPU-only PyTorch first
RUN pip install --no-cache-dir --index-url https://download.pytorch.org/whl/cpu torch

# Install remaining dependencies
RUN pip install --no-cache-dir -r requirements.txt


# Copy application code
COPY app ./app
COPY .env ./.env

# Expose port
EXPOSE 8000

# Run server
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
