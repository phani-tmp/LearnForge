
# Use the official community Manim image which includes dependencies and LaTeX
FROM manimcommunity/manim:v0.18.1

# Switch to root to install system packages and python libs
USER root

# Install Google Cloud SDK (for gcloud auth if needed by GCS lib) and other utils
RUN apt-get update && apt-get install -y \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Install Python dependencies for the worker API
RUN pip install --no-cache-dir \
    fastapi \
    uvicorn \
    google-cloud-storage \
    python-multipart

# Create app directory
WORKDIR /app

# Copy the worker script
COPY cloud_worker.py /app/cloud_worker.py

# Expose the port Cloud Run expects (8080)
EXPOSE 8080

# Run the web server
CMD ["uvicorn", "cloud_worker:app", "--host", "0.0.0.0", "--port", "8080"]
