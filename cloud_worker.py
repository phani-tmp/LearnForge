
import os
import shutil
import subprocess
import tempfile
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from google.cloud import storage
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("CloudWorker")
# Force Rebuild: 2025-12-26 v2

app = FastAPI()

# --- CONFIGURATION ---
STORAGE_BUCKET = os.environ.get("GCP_STORAGE_BUCKET")
if not STORAGE_BUCKET:
    logger.warning("GCP_STORAGE_BUCKET env var not set! Uploads will fail unless set.")

class RenderRequest(BaseModel):
    scene_id: str
    code: str
    quality: str = "-qm" # Default to Medium (720p) for speed

@app.get("/")
def health_check():
    return {"status": "ready", "service": "Manim Cloud Worker"}

@app.post("/render")
async def render_scene(request: RenderRequest):
    logger.info(f"🚀 Received Render Job: {request.scene_id} ({request.quality})")
    
    # Create a temporary directory for this job
    with tempfile.TemporaryDirectory() as temp_dir:
        # 1. Write the Python Scene File
        scene_file_path = os.path.join(temp_dir, f"scene_{request.scene_id}.py")
        with open(scene_file_path, "w") as f:
            f.write(request.code)
        
        # 2. Run Manim
        # Command: manim -qm --media_dir . scene.py MyScene
        # We output to current dir for easier finding
        cmd = [
            "manim",
            request.quality,
            "--media_dir", temp_dir,
            "--disable_caching",
            "--progress_bar", "none",
            scene_file_path, 
            "MyScene"
        ]
        
        logger.info(f"Executing: {' '.join(cmd)}")
        
        try:
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=300, # 5 min limit
                cwd=temp_dir
            )
            
            if result.returncode != 0:
                logger.error(f"Manim Failed:\n{result.stderr}")
                return {"success": False, "error": result.stderr or result.stdout}
            
            logger.info("✅ Manim Render Success")
            
        except subprocess.TimeoutExpired:
            return {"success": False, "error": "Render timed out (5 mins)"}
        except Exception as e:
            return {"success": False, "error": str(e)}

        # 3. Find Output File
        # Manim structure: {media_dir}/videos/{scene_name_no_ext}/{quality_dir}/MyScene.mp4
        # OR just search for .mp4
        output_file = None
        for root, dirs, files in os.walk(temp_dir):
            for file in files:
                if file.endswith(".mp4"):
                    output_file = os.path.join(root, file)
                    break
        
        if not output_file:
            return {"success": False, "error": "No output video file found"}

        # 4. Upload to GCS
        if not STORAGE_BUCKET:
             return {"success": False, "error": "GCP_STORAGE_BUCKET not configured"}
            
        try:
            client = storage.Client()
            bucket = client.bucket(STORAGE_BUCKET)
            blob_name = f"renders/{request.scene_id}_{os.urandom(4).hex()}.mp4"
            blob = bucket.blob(blob_name)
            
            logger.info(f"⬆️ Uploading to gs://{STORAGE_BUCKET}/{blob_name}...")
            blob.upload_from_filename(output_file)
            
            # Make public or generate signed URL
            # Ideally, we return a signed URL or public URL if bucket is public
            # For simplicity/speed plan, let's assume public read or return gs:// URI
            # But frontend needs HTTPS. 
            # We'll return the public media link (requires bucket to be public compliant or signed)
            
            # Return gs:// URI directly. The Local Agent (client) will sign it.
            # This avoids "IAM Service Account Credential Signing" errors on Cloud Run.
            gs_uri = f"gs://{STORAGE_BUCKET}/{blob_name}"

            logger.info(f"✅ Upload Complete: {gs_uri}")
            return {
                "success": True, 
                "video_url": gs_uri, # Returns gs://...
                "logs": result.stdout
            }
            
        except Exception as e:
            logger.error(f"Upload Failed: {e}")
            return {"success": False, "error": f"Upload failure: {str(e)}"}
