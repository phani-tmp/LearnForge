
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
                The error log explicitly states: docker: Cannot connect to the Docker daemon... Is the docker daemon running?. This indicates that the **Docker application is not running or not accessible** on the host machine. This is an infrastructure error, not a code error.
        However, the provided Python code is syntactically correct and valid Manim code. I will provide the clean inner code block below. You must ensure Docker is running on your machine to render this.
                # Guaranteed Fallback
                title = Text("Fallback", font_size=36, color=BLUE)
                title.to_edge(UP)
                circle = Circle(radius=1.5, color=BLUE, fill_opacity=0.3)
                square = Square(side_length=2.5, color=GREEN, fill_opacity=0.3)
                self.play(Write(title), Create(circle))
                self.play(Transform(circle, square))
                # self.wait() is handled by the template now
                self.play(FadeOut(title), FadeOut(circle))
        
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
