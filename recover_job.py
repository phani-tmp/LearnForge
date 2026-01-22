import os
import re
import subprocess

job_dir = "/Users/phanindratupakula/Desktop/video generation copy/temp/jobs/job_1764904237895"
output_file = "/Users/phanindratupakula/Desktop/video generation copy/videos/recovered_job_1764904237895.mp4"
list_file = os.path.join(job_dir, "recovery_list.txt")

# Get all rendered video files
files = [f for f in os.listdir(job_dir) if f.endswith("_rendered.mp4")]

# Sort by scene number (X_Y)
def sort_key(filename):
    match = re.match(r"scene_(\d+)_(\d+)_rendered\.mp4", filename)
    if match:
        return int(match.group(1)), int(match.group(2))
    return 0, 0

files.sort(key=sort_key)

if not files:
    print("No rendered files found.")
    exit(1)

print(f"Found {len(files)} rendered segments.")

# Create FFmpeg concat list
with open(list_file, "w") as f:
    for filename in files:
        # Check if audio exists for this scene to ensure we are concatenating valid pairs if needed
        # But here we just want to stitch the video segments that were rendered.
        # Ideally we should merge audio+video first if they aren't already merged.
        # Wait, the `_rendered.mp4` from Manim usually has NO audio.
        # The `agent.js` logic merges them into `final_X_Y.mp4` or similar.
        # Let's check if `final_` files exist.
        pass

# RE-EVALUATION: 
# The `_rendered.mp4` files are pure Manim output (silent).
# The `agent.js` creates `final_scene_id.mp4` (or similar) which has audio.
# Let's check if `final_` files exist in the file list I saw earlier.
# Looking at the `list_dir` output... I DO NOT see any `final_` files.
# This means the job crashed BEFORE the final compilation step for any scene?
# OR, `agent.js` creates them in a loop.
# Wait, `createAnimatedSegment` creates `final_...`.
# I don't see `final_` files in the `list_dir` output.
# I see `audio_X_Y.mp3` and `scene_X_Y_rendered.mp4`.
# So I need to MERGE them first, THEN concatenate.

# UPDATED PLAN:
# 1. For each scene X_Y:
#    - Look for `scene_X_Y_rendered.mp4` and `audio_X_Y.mp3`.
#    - Merge them into `temp_recovered_X_Y.mp4`.
# 2. Concatenate all `temp_recovered_X_Y.mp4`.

with open(list_file, "w") as list_f:
    for filename in files:
        match = re.match(r"scene_(\d+)_(\d+)_rendered\.mp4", filename)
        if not match: continue
        
        scene_id = f"{match.group(1)}_{match.group(2)}"
        audio_file = f"audio_{scene_id}.mp3"
        video_path = os.path.join(job_dir, filename)
        audio_path = os.path.join(job_dir, audio_file)
        temp_output = os.path.join(job_dir, f"recovered_segment_{scene_id}.mp4")
        
        if os.path.exists(audio_path):
            print(f"Merging {scene_id}...")
            # Simple merge
            cmd = [
                "ffmpeg", "-y",
                "-i", video_path,
                "-i", audio_path,
                "-c:v", "libx264", "-c:a", "aac",
                "-vf", "tpad=stop_mode=clone:stop_duration=0.5", # Add a tiny hold to prevent cuts
                "-shortest", # Cut to shortest stream (usually audio)
                temp_output
            ]
            subprocess.run(cmd, check=False, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            
            if os.path.exists(temp_output):
                list_f.write(f"file '{temp_output}'\n")
        else:
            print(f"No audio for {scene_id}, skipping merge.")
            # Just use video? No, better to skip or use silent video.
            # Let's use silent video if audio missing.
            list_f.write(f"file '{video_path}'\n")

print("Concatenating all segments...")
subprocess.run([
    "ffmpeg", "-y",
    "-f", "concat",
    "-safe", "0",
    "-i", list_file,
    "-c", "copy",
    output_file
], check=True)

print(f"Recovered video saved to: {output_file}")
