
from manim import *
import numpy as np
import random
import math

# Optional imports (will work if installed)
try:
    from manim_physics import *
except ImportError:
    pass
try:
    from manim_ml.neural_network import NeuralNetwork, FeedForwardLayer
except ImportError:
    pass

class MyScene(ThreeDScene):
    def construct(self):
        # NO HEADER - Handled by UI
        
        # --- PREMIUM STYLE CONFIG ---
        self.camera.background_color = "#0f172a" # Dark Slate (SaaS Look)
        Text.set_default(font="Arial", color=WHITE) # Sans-Serif Default
        
        # Style Constants (Available to AI)
        PRIMARY = "#3b82f6"   # Vibrant Blue
        SECONDARY = "#10b981" # Emerald Green
        ACCENT = "#8b5cf6"    # Violet
        TEXT_COLOR = "#f8fafc" # Off-white

        
        # Main Content
                # The error log indicates that the Docker Daemon is not running.
        # This is an environment issue, not a Python code error.
        # You must start the Docker Desktop application on your computer.
        # Since the original code was not provided in the prompt, 
        # this is a placeholder scene to prevent a crash.
        # 1. Open Docker Desktop.
        # 2. Wait for it to fully start.
        # 3. Re-run your original script.
        message = Text("Error: Docker is not running", color=RED)
        sub_message = Text("Please start Docker Desktop", color=WHITE).scale(0.7)
        sub_message.next_to(message, DOWN)
        self.play(Write(message))
        self.play(FadeIn(sub_message))
        self.wait(2)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 5
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
