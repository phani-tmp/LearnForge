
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
                The error log indicates a **System Error** (docker: Cannot connect to the Docker daemon), meaning the Docker service is not running on the machine attempting to render the video. The Python code itself is syntactically correct for Manim.
        However, to ensure the code is robust and free of indentation errors (which often occur when copy-pasting code blocks), here is the corrected, unindented inner code block.
        # Scene 1: Ancient Origins: The Method of Exhaustion and Archimedes - Part 4
        # Duration: ~16 seconds
        # 1. Setup Objects
        radius_val = 2.5
        # The constant circle (The Goal)
        circle = Circle(radius=radius_val, color=BLUE, stroke_width=4)
        # The approximating polygon: Starts at 12 sides (visual continuation), transforms to 96
        # We start with 12 to make the transformation to 96 visually distinct
        poly = RegularPolygon(n=12, radius=radius_val, color=YELLOW, stroke_width=3)
        poly_96 = RegularPolygon(n=96, radius=radius_val, color=YELLOW, stroke_width=3)
        # Text Label
        text_exhaustion = Text("Method of Exhaustion", font_size=42, color=WHITE).to_edge(UP)
        # Modern Calculus Symbol (The Integral)
        # Using MathTex as required
        integral_sym = MathTex(r"\int", font_size=300, color=TEAL).move_to(ORIGIN)
        # Group for cleaner manipulation
        diagram_group = VGroup(circle, poly)
        # 2. Animation Sequence
        # Initial State: Fade in the circle and the low-res polygon (0s - 1.5s)
        self.play(
            FadeIn(circle),
            Create(poly),
            run_time=1.5,
            rate_func=smooth
        )
        # Transformation: Polygon becomes 96-sided (1.5s - 6.0s)
        # Narration: "Archimedes carried this calculation all the way to 96-sided polygons."
        self.play(
            Transform(poly, poly_96),
            run_time=4.5,
            rate_func=linear # Linear emphasizes the step-by-step calculation nature
        )
        # Text Overlay (6.0s - 8.5s)
        # Narration: "While this wasn't infinite integration..."
        self.play(
            Write(text_exhaustion),
            run_time=2.5,
            rate_func=smooth
        )
        self.wait(0.5)
        # Overlay Integral Symbol (9.0s - 13.0s)
        # Narration: "...this method of arbitrary approximation was the earliest intellectual ancestor..."
        # The polygon and circle fade slightly to background, Integral appears on top
        self.play(
            diagram_group.animate.set_opacity(0.3),
            FadeIn(integral_sym),
            run_time=4.0,
            rate_func=smooth
        )
        # Hold for conclusion (13.0s - 16.0s)
        # Narration: "...to the concept of limits found in modern calculus."
        self.wait(3)
        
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
