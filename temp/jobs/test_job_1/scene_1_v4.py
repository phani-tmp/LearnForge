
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
                The error log indicates a failure in the Docker environment (docker: Error response from daemon: failed to resolve reference "docker.io/manimcommunity/manim:latest-full": ... not found). This suggests the system is trying to pull a Docker image tag (latest-full) that does not exist or cannot be found.
        However, the Python code provided in the "BROKEN CODE" section is syntactically correct Manim Community code. Since I can only update the Python code and not the Docker execution command, I will provide the clean, correct inner code.
        If you have control over the Docker command, please change the image tag from manimcommunity/manim:latest-full to manimcommunity/manim:latest or manimcommunity/manim:v0.18.0.
        Here is the correct inner code:
        eq = MathTex(r"E = mc^2", font_size=96)
        eq.set_color(YELLOW)
        self.play(Write(eq))
        circle = Circle()
        circle.surround(eq)
        self.play(Create(circle))
        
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
