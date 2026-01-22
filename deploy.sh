
#!/bin/bash
set -e

# Configuration
PROJECT_ID=$(gcloud config get-value project)
SERVICE_NAME="manim-worker"
REGION="us-central1"
BUCKET_NAME="${PROJECT_ID}-renders" # Auto-create a bucket name

echo "🚀 Deploying Manim Worker to Google Cloud Run..."
echo "Project: $PROJECT_ID"
echo "Region: $REGION"

if [ -z "$PROJECT_ID" ]; then
  echo "❌ Error: No GCP Project selected. Run 'gcloud config set project [ID]'"
  exit 1
fi

# 1. Enable Services (Quiet mode)
echo "🛠️ Enabling Cloud Run & Container Registry..."
gcloud services enable run.googleapis.com containerregistry.googleapis.com cloudbuild.googleapis.com --quiet

# 2. Create Bucket (if not exists)
echo "🪣 Ensuring Storage Bucket ($BUCKET_NAME) exists..."
gsutil mb -l $REGION gs://$BUCKET_NAME/ || echo "Bucket might already exist, skipping."

# Configure CORS for the bucket (so web app can play video)
echo '[{"origin": ["*"], "responseHeader": ["Content-Type"], "method": ["GET", "HEAD"], "maxAgeSeconds": 3600}]' > cors.json
gsutil cors set cors.json gs://$BUCKET_NAME/
rm cors.json


# 3. Build & Deploy
IMAGE_URL="us-central1-docker.pkg.dev/$PROJECT_ID/manim-repo/$SERVICE_NAME"

echo "🐳 Building & Deploying Container..."
gcloud builds submit --tag $IMAGE_URL . --quiet

echo "☁️ Deploying to Cloud Run..."
gcloud run deploy $SERVICE_NAME \
  --image $IMAGE_URL \
  --platform managed \
  --region $REGION \
  --allow-unauthenticated \
  --memory 4Gi \
  --cpu 2 \
  --set-env-vars GCP_STORAGE_BUCKET=$BUCKET_NAME \
  --quiet


# 4. Success
echo "✅ Deployment Complete!"
URL=$(gcloud run services describe $SERVICE_NAME --platform managed --region $REGION --format 'value(status.url)')
echo "🌍 Worker URL: $URL"
echo ""
echo "👉 Update 'CLOUD_WORKER_URL' in agent.js with this URL."
