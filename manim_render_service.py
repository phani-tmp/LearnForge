#!/usr/bin/env python3
"""
MANIM RENDER SERVICE - FIXED VERSION (RESTORED)
Handles local rendering with proper error handling and file detection.
"""
import subprocess
import sys
import os
import shutil
import tempfile
import json
from pathlib import Path
import re

class ManimRenderer:
    def __init__(self):
        # CORRECTED quality flags for Manim v0.18.1
        self.quality_map = {
            "-ql": {  # Low quality
                "resolution": "854,480",
                "fps": 15,
                "output_dir": "480p15"
            },
            "-qm": {  # Medium quality
                "resolution": "1280,720", 
                "fps": 30,
                "output_dir": "720p30"
            },
            "-qh": {  # High quality
                "resolution": "1920,1080",
                "fps": 60,
                "output_dir": "1080p60"
            }
        }
        
        # Common error patterns to auto-fix
        self.error_patterns = {
            "ease_out_sine": "rate_func=smooth",
            "ease_in_out_back": "rate_func=smooth", 
            "WOOD": "color=GOLD",
            "BROWN": "color='#8B4513'",  # Brown hex code
            "TOP": "UP",
            "BOTTOM": "DOWN"
        }
    
    def preprocess_code(self, scene_path):
        """Fix common AI-generated errors BEFORE rendering"""
        try:
            with open(scene_path, 'r') as f:
                content = f.read()
            
            # Track fixes made
            fixes = []
            
            # Apply error pattern fixes
            for bad, good in self.error_patterns.items():
                pattern = re.compile(rf'\b{bad}\b')
                if pattern.search(content):
                    content = pattern.sub(good, content)
                    fixes.append(f"{bad} → {good}")
            
            # Ensure rate_functions import if needed
            if "rate_functions.ease_out_back" in content:
                if "from manim.utils.rate_functions import" not in content:
                    # Add import after manim import
                    content = content.replace(
                        "from manim import *",
                        "from manim import *\nfrom manim.utils.rate_functions import *"
                    )
                    fixes.append("Added rate_functions import")
            
            # Ensure THREE_D_SCENE import if 3D
            if "ThreeDScene" in content:
                if "from manim import *" in content:
                    # ThreeDScene is already included in "*"
                    pass
            
            # Save fixed code
            if fixes:
                backup_path = scene_path + ".backup"
                shutil.copy2(scene_path, backup_path)
                
                with open(scene_path, 'w') as f:
                    f.write(content)
                
                print(f"🔧 Preprocessed fixes: {', '.join(fixes)}")
            
            return True, fixes
                
        except Exception as e:
            return False, [f"Preprocessing error: {str(e)}"]
    
    def validate_scene_file(self, scene_path):
        """Enhanced validation with code checking"""
        try:
            with open(scene_path, 'r') as f:
                content = f.read()
            
            checks = []
            
            # 1. Basic structure
            if "class MyScene" not in content:
                return False, "Scene class 'MyScene' not found"
            checks.append("✓ Has MyScene class")
            
            # 2. Manim imports
            if "from manim import" not in content and "import manim" not in content:
                return False, "Manim imports missing"
            checks.append("✓ Has Manim imports")
            
            # 3. Check for construct method
            if "def construct" not in content:
                return False, "construct() method missing"
            checks.append("✓ Has construct() method")
            
            # 4. Check for dangerous patterns
            dangerous_patterns = [
                (r'\bease_out_sine\b', "Invalid rate function"),
                (r'\bWOOD\b', "Undefined color constant"),
                (r'\bBROWN\b', "Undefined color constant"),
                (r'exec\(', "Dangerous exec() call"),
                (r'eval\(', "Dangerous eval() call")
            ]
            
            errors = []
            for pattern, message in dangerous_patterns:
                if re.search(pattern, content):
                    errors.append(f"{message}: {pattern}")
            
            if errors:
                return False, f"Dangerous patterns: {', '.join(errors)}"
            
            checks.append("✓ No dangerous patterns")
            
            return True, " | ".join(checks)
            
        except Exception as e:
            return False, str(e)

    def _check_latex_installation(self):
        """Verify LaTeX is installed and working"""
        import tempfile
        test_file = tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False)
        
        test_content = '''from manim import *
class LatexTest(Scene):
    def construct(self):
        tex = MathTex(r"\\\\frac{1}{2} = 0.5")
        self.add(tex)
        self.wait(1)'''
        
        try:
            test_file.write(test_content)
            test_file.close()
            
            # Try to render it
            test_result = self.render_scene(test_file.name, 
                                          os.path.dirname(test_file.name), 
                                          "-ql", 
                                          False)  # Local render
            
            if test_result:
                print("✅ LaTeX test PASSED - equations should render")
                return True
            else:
                print("❌ LaTeX test FAILED - equations won't render")
                return False
                
        finally:
            try:
                os.unlink(test_file.name)
            except:
                pass
    
    def render_scene(self, scene_file_path, job_dir, quality_flag="-ql", use_docker=False):
        """Main rendering method with optional Docker support"""
        print(f"\n{'='*60}")
        print(f"🚀 MANIM RENDER SERVICE STARTING")
        print(f"📁 Scene: {Path(scene_file_path).name}")
        print(f"  Job Dir: {job_dir}")
        print(f"🎯 Quality: {quality_flag}")
        print(f"🐳 Docker: {use_docker}")
        print(f"{'='*60}\n")
        
        # Convert to absolute paths
        scene_file_path = os.path.abspath(scene_file_path)
        job_dir = os.path.abspath(job_dir)
        
        # Step 1: Preprocess code (FIX AI ERRORS)
        print("  Step 1: Preprocessing code...")
        preprocess_success, fixes = self.preprocess_code(scene_file_path)
        if not preprocess_success:
            print(f"❌ Preprocessing failed: {fixes}")
            return None
        
        # Step 2: Validate scene file
        print("🔍 Step 2: Validating scene file...")
        is_valid, message = self.validate_scene_file(scene_file_path)
        if not is_valid:
            print(f"❌ Validation failed: {message}")
            return None
        print(f"✅ {message}")

        # Step 3: Check LaTeX if using MathTex
        print("🔤 Step 3: Checking for MathTex in scene...")
        with open(scene_file_path, 'r') as f:
            content = f.read()
            if "MathTex" in content or "Tex" in content:
                print("⚠️ Scene contains LaTeX - verifying LaTeX installation")
                if not use_docker and not self._check_latex_installation():
                     print("❌ WARNING: LaTeX may not render properly locally")
        
        # Get quality settings
        quality_config = self.quality_map.get(quality_flag, self.quality_map["-ql"])
        
        try:
            if use_docker:
                output_path = self._render_with_docker(
                    scene_file_path, job_dir, quality_config
                )
            else:
                output_path = self._render_locally(
                    scene_file_path, job_dir, quality_config
                )
            
            if output_path:
                print(f"\n{'='*60}")
                print(f"✅ RENDER SUCCESSFUL!")
                print(f"📹 Output: {output_path}")
                print(f"{'='*60}")
                return output_path
            else:
                return None
                
        except Exception as e:
            print(f"💥 Render process failed: {str(e)}")
            import traceback
            traceback.print_exc()
            return None
    
    def _render_locally(self, scene_file_path, job_dir, quality_config):
        """Render using local Manim installation"""
        print("🏠 Step 3: Starting LOCAL render...")
        
        # Create temp directory
        temp_dir = tempfile.mkdtemp(prefix="manim_local_")
        print(f"📂 Temp dir: {temp_dir}")
        
        try:
            # Build command for local rendering
            scene_dir = os.path.dirname(scene_file_path)
            scene_name = "MyScene"
            
            command = [
                sys.executable, "-m", "manim",
                scene_file_path,
                scene_name,
                "--resolution", quality_config["resolution"],
                "--frame_rate", str(quality_config["fps"]),
                "--media_dir", temp_dir,
                "--output_dir", temp_dir,
                "--format", "mp4",
                "--progress_bar", "none",
                "-v", "WARNING",
                "--disable_caching"  # Important for CI/CD
            ]
            
            print(f"🛠️ Command: {' '.join(command)}")
            
            # Execute
            result = subprocess.run(
                command,
                capture_output=True,
                text=True,
                timeout=300,  # 5 minute timeout
                cwd=scene_dir
            )
            
            # Log results
            if result.returncode != 0:
                print(f"❌ Manim failed with code {result.returncode}")
                if result.stderr:
                    print(f"  Stderr: {result.stderr[:1000]}")
                return None
            
            print(f"✅ Manim executed successfully")
            
            # Find output file
            output_file = self._find_output_file(temp_dir, scene_name, quality_config["output_dir"])
            if not output_file:
                print(f"❌ Could not find output file in {temp_dir}")
                return None
            
            # Move to job directory
            final_path = os.path.join(job_dir, f"{Path(scene_file_path).stem}_rendered.mp4")
            shutil.move(output_file, final_path)
            
            return final_path
            
        finally:
            # Cleanup
            try:
                shutil.rmtree(temp_dir, ignore_errors=True)
                print(f"🧹 Cleaned up temp directory")
            except:
                pass
    
    def _render_with_docker(self, scene_file_path, job_dir, quality_config):
        """Render using Docker (with LaTeX support)"""
        print("🐳 Step 3: Starting DOCKER render...")
        
        # Mount paths
        host_work_dir = os.path.dirname(scene_file_path)
        scene_in_container = f"/manim/{os.path.basename(scene_file_path)}"
        
        # Use STABLE Docker image with LaTeX
        docker_image = "manimcommunity/manim:v0.18.1"
        
        # Build Docker command
        command = [
            "docker", "run", "--rm",
            "--user", "root",  # Fix permission issues on host mount
            "-v", f"{host_work_dir}:/manim",
            docker_image,
            "manim",
            scene_in_container,
            "MyScene",
            "--resolution", quality_config["resolution"],
            "--frame_rate", str(quality_config["fps"]),
            "--format", "mp4",
            "--progress_bar", "none",
            "-v", "WARNING"
        ]
        
        print(f"🐳 Docker command: {' '.join(command)}")
        
        try:
            result = subprocess.run(
                command,
                capture_output=True,
                text=True,
                timeout=300,  # 5 minute timeout
                cwd=host_work_dir
            )
            
            if result.returncode != 0:
                print(f"❌ Docker render failed: {result.stdout}\n{result.stderr}")
                return None
            
            print("✅ Docker render completed")
            
            # Docker outputs to media/videos/ in the mounted directory
            media_dir = os.path.join(host_work_dir, "media", "videos")
            output_file = self._find_output_file(media_dir, "MyScene", quality_config["output_dir"])
            
            if output_file and os.path.exists(output_file):
                final_path = os.path.join(job_dir, f"{Path(scene_file_path).stem}_docker.mp4")
                shutil.move(output_file, final_path)
                return final_path
            else:
                print(f"❌ Could not find Docker output in {media_dir}")
                return None
                
        except subprocess.TimeoutExpired:
            print("⏰ Docker render timed out after 5 minutes")
            return None
        except Exception as e:
            print(f"💥 Docker error: {str(e)}")
            return None

    def _find_output_file(self, search_dir, scene_name, quality_dir):
        """Find the rendered video file with improved logic"""
        print(f"🔍 Searching for output in: {search_dir}")
        
        # Manim v0.18+ structure:
        # /media/videos/scene_name/1080p60/SceneName.mp4
        # OR just /media/videos/scene_name/480p15/SceneName.mp4
        
        possible_paths = [
            # Direct quality folder (Manim standard)
            os.path.join(search_dir, "videos", quality_dir, f"{scene_name}.mp4"),
            # Sometimes just in videos/
            os.path.join(search_dir, "videos", f"{scene_name}.mp4"),
            # Legacy/Root
            os.path.join(search_dir, quality_dir, f"{scene_name}.mp4"),
            os.path.join(search_dir, f"{scene_name}.mp4"),
            # Docker specific
            os.path.join(search_dir, "media", "videos", quality_dir, f"{scene_name}.mp4"),
            os.path.join(search_dir, "media", "videos", f"{scene_name}.mp4"),
        ]
        
        for path in possible_paths:
            if os.path.exists(path):
                print(f"✅ Found output: {path}")
                return path
        
        # Fallback: Search recursively
        print("🔍 Performing recursive search...")
        for root, dirs, files in os.walk(search_dir):
            for file in files:
                if file.endswith('.mp4') and scene_name.lower() in file.lower():
                    found_path = os.path.join(root, file)
                    print(f"✅ Found MP4: {found_path}")
                    return found_path
        
        return None

if __name__ == '__main__':
    # Command line interface
    if len(sys.argv) < 3:
        print("Usage: python manim_render_service.py <scene_file> <job_dir> [quality] [--docker]")
        print("Quality: -ql (low), -qm (medium), -qh (high)")
        print("Example: python manim_render_service.py scene.py ./output -qm --docker")
        sys.exit(1)
    
    scene_file = sys.argv[1]
    job_dir = sys.argv[2]
    quality = "-qm"  # Default
    
    # Parse arguments
    use_docker = "--docker" in sys.argv
    for arg in sys.argv[3:]:
        if arg in ["-ql", "-qm", "-qh"]:
            quality = arg
    
    # Ensure job directory exists
    os.makedirs(job_dir, exist_ok=True)
    
    renderer = ManimRenderer()
    
    # CAPTURE ALL OUTPUT FOR DEBUGGING
    import traceback
    try:
        result = renderer.render_scene(scene_file, job_dir, quality, use_docker)
        
        if result:
            print(f"SUCCESS_PATH:{result}")
            sys.exit(0)
        else:
            print("❌ Render failed - no output path returned")
            sys.exit(1)
            
    except Exception as e:
        print(f"💥 TOP-LEVEL ERROR: {str(e)}")
        print(f"📝 TRACEBACK:")
        traceback.print_exc()
        sys.exit(1)