#!/usr/bin/env python3
import subprocess
import os

# Create a simple test scene WITHOUT LaTeX (Circle)
test_scene = '''from manim import *
class MyScene(Scene):
    def construct(self):
        # Test 1: Trivial
        eq1 = MathTex("x")
        self.add(eq1)
        self.wait(1)
'''

# Use local path (avoid /var/folders mount issues on Mac)
local_scene_path = os.path.abspath("debug_test.py")
output_dir = os.path.abspath("debug_output")
os.makedirs(output_dir, exist_ok=True)

with open(local_scene_path, 'w') as f:
    f.write(test_scene)

print(f"🧪 Test scene written to: {local_scene_path}")

# Test 2: Run with your render service
print("\n🔍 Test 2: Running with your render service...")
cmd = [
    "python3", "manim_render_service.py",
    local_scene_path,
    output_dir,
    "-ql",
    "--docker"
]
print(f"Command: {' '.join(cmd)}")

result = subprocess.run(cmd, capture_output=True, text=True)
print(f"Return code: {result.returncode}")
print(f"Stdout:\n{result.stdout}")
print(f"Stderr:\n{result.stderr}")

# Cleanup
# os.unlink(local_scene_path) # Keep it for inspection if needed
