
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
                # Scene 1: Ancient Beginnings: The Method of Exhaustion and Archimedes - Part 2
        # Time estimate: ~11.7 seconds
        # 1. Setup Geometry
        radius = 2.0
        circle = Circle(radius=radius, color=WHITE, stroke_width=4)
        # Calculate Inner Square (Inscribed)
        # Diagonal of square = Diameter of circle = 2*r
        # Side length * sqrt(2) = 2*r  => Side = (2*r) / sqrt(2) = r*sqrt(2) * 2 / 2 ... wait.
        # Side = 2*r / sqrt(2) = r * sqrt(2)
        inner_side = radius * np.sqrt(2) * 2 # Wait, diagonal is 2r. s^2 + s^2 = (2r)^2 -> 2s^2 = 4r^2 -> s^2 = 2r^2 -> s = r*sqrt(2).
        # Let's re-verify: r=2. s = 2*1.414 = 2.828. 
        # Square(side_length=2.828). Radius from center to corner = sqrt(1.414^2 + 1.414^2) = sqrt(2 + 2) = 2. Correct.
        inner_square = Square(side_length=radius * np.sqrt(2) * 2 / np.sqrt(2), color=BLUE, stroke_width=4) 
        # Simplified: side = radius * np.sqrt(2) * 2 / 1.414... No.
        # Simple math: Diagonal d = 4. s = d / sqrt(2) = 4 / sqrt(2) = 2 * sqrt(2).
        inner_square = Square(side_length=2 * np.sqrt(2), color=BLUE, stroke_width=4)
        # To make it look "Inscribed" with axis-aligned square, we need to rotate it 45 degrees?
        # No, standard Square is axis aligned. Circle is round.
        # If Square is axis aligned, corners are at (+-s/2, +-s/2).
        # Distance is sqrt(s^2/4 + s^2/4) = s/sqrt(2).
        # We want s/sqrt(2) = r. s = r*sqrt(2).
        # If we do this, the corners touch the circle at 45, 135, 225, 315 degrees.
        # This looks good.
        # Calculate Outer Square (Circumscribed)
        # Side length = Diameter = 2*r
        outer_square = Square(side_length=2 * radius, color=GREEN, stroke_width=4)
        # Text and Labels
        title = MathTex(r"\text{Method of Exhaustion}").to_edge(UP)
        inequality = MathTex(
            r"A_{in}", r" < ", r"A_{circle}", r" < ", r"A_{out}"
        )
        inequality.set_color_by_tex(r"A_{in}", BLUE)
        inequality.set_color_by_tex(r"A_{out}", GREEN)
        inequality.set_color_by_tex(r"A_{circle}", WHITE)
        inequality.next_to(outer_square, DOWN, buff=0.5)
        # Grouping for clean transforms
        shapes = VGroup(circle, inner_square, outer_square)
        shapes.move_to(ORIGIN)
        # 2. Animation Sequence
        # Intro: Title and Circle (0s - 3s)
        self.play(
            Write(title, run_time=1, rate_func=smooth),
            Create(circle, run_time=2, rate_func=smooth)
        )
        # Step 1: The Inner Trap (3s - 6s)
        # "He realized he could trap the mysterious curved area..."
        self.play(
            Create(inner_square, run_time=1.5, rate_func=smooth),
        )
        self.play(
            inner_square.animate.set_fill(BLUE, opacity=0.2),
            run_time=1.5, 
            rate_func=smooth
        )
        # Step 2: The Outer Trap (6s - 9s)
        # "...between two shapes he already understood: polygons."
        self.play(
            Create(outer_square, run_time=1.5, rate_func=smooth)
        )
        self.play(
            outer_square.animate.set_fill(GREEN, opacity=0.1), # Lower opacity to see inner
            run_time=1.5,
            rate_func=smooth
        )
        # Step 3: The Mathematical Insight (9s - 11.7s)
        # Visualizing the inequality
        self.play(
            Write(inequality, run_time=2, rate_func=smooth)
        )
        # Final pause to hit exact timing and let viewer absorb
        self.wait(0.732)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 11.732
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
