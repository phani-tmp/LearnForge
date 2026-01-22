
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
                # Scene 1: Ancient Beginnings: The Method of Exhaustion and Archimedes - Part 4
        # Duration: ~14.228 seconds
        # Define objects
        radius = 2.5
        center_circle = Circle(radius=radius, color=WHITE, stroke_width=2)
        # Start with a lower resolution polygon (e.g., 12-gon) to show the transition
        # Archimedes doubled sides: 6 -> 12 -> 24 -> 48 -> 96
        poly_start = RegularPolygon(n=12, radius=radius, color=BLUE)
        poly_start.set_fill(BLUE, opacity=0.3)
        # The target 96-gon
        poly_96 = RegularPolygon(n=96, radius=radius, color=BLUE)
        poly_96.set_fill(BLUE, opacity=0.5)
        # Archimedes' Approximation Text
        # 3 10/71 < pi < 3 1/7
        pi_approx = MathTex(r"3\frac{10}{71} < \pi < 3\frac{1}{7}")
        pi_approx.scale(0.8)
        pi_approx.next_to(center_circle, DOWN, buff=0.5)
        # Modern Integral Symbol
        integral_sym = MathTex(r"\int")
        integral_sym.scale(5)
        integral_sym.set_color(YELLOW)
        integral_sym.move_to(center_circle.get_center())
        # Grouping for clean transitions
        visuals = VGroup(center_circle, poly_start)
        # ANIMATION SEQUENCE
        # 1. Setup (0.0s - 1.0s)
        self.add(visuals)
        self.wait(1)
        # 2. Transform to 96-gon (1.0s - 5.0s)
        # Narration: "Archimedes carried this up to a 96-sided polygon..."
        self.play(
            ReplacementTransform(poly_start, poly_96),
            run_time=4,
            rate_func=smooth
        )
        # 3. Show Pi Approximation (5.0s - 8.0s)
        # Narration: "...to accurately approximate Pi."
        self.play(
            Write(pi_approx),
            run_time=2
        )
        self.wait(1)
        # 4. Transition to Integral (8.0s - 14.228s)
        # Narration: "This concept of using infinite steps... is the direct ancestor of modern integral calculus."
        self.play(
            FadeOut(pi_approx),
            FadeOut(poly_96),
            FadeIn(integral_sym),
            center_circle.animate.set_fill(TEAL, opacity=0.2), # Visualizing 'Area'
            run_time=3,
            rate_func=smooth
        )
        # Hold for remaining narration
        self.wait(3.228)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 14.228
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
