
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
                # Scene 1: Ancient Beginnings: The Method of Exhaustion and Archimedes - Part 1
        # Setup for the visual style
        background_rect = Rectangle(
            width=16, 
            height=9, 
            fill_color=GREY_E, 
            fill_opacity=1, 
            stroke_width=0
        ).set_z_index(-1)
        # 1. The Circle (The Problem)
        # We create a circle that looks hand-drawn by keeping the stroke simple and white against the dark background.
        circle = Circle(radius=2.5, color=WHITE, stroke_width=6)
        circle_center = Dot(ORIGIN, color=WHITE)
        # 2. The Ruler (The Tool)
        # Constructing a ruler using straight lines and a rectangle
        ruler_body = Rectangle(width=6, height=0.8, color=GOLD, fill_color=GOLD_E, fill_opacity=1)
        ruler_ticks = VGroup()
        # Create tick marks
        for i in range(13):
            x_pos = -2.4 + (i * 0.4)
            tick = Line(
                start=UP * 0.4 + RIGHT * x_pos, 
                end=UP * 0.1 + RIGHT * x_pos, 
                color=BLACK, 
                stroke_width=2
            )
            ruler_ticks.add(tick)
        ruler = VGroup(ruler_body, ruler_ticks)
        # Position ruler initially above the frame
        ruler.move_to(UP * 5)
        # 3. The Question (The Unknown Area)
        # MathTex for the question mark
        question_mark = MathTex("?").scale(4).set_color(YELLOW)
        # ANIMATION SEQUENCE (Approx 12.62s)
        # Background setup (Instant)
        self.add(background_rect)
        # Part 1: Drawing the Circle (0s - 2.5s)
        # "Long before the formal invention of calculus..."
        self.play(
            Create(circle),
            FadeIn(circle_center),
            run_time=2.5,
            rate_func=smooth
        )
        # Part 2: The Ruler Attempts to Measure (2.5s - 8.5s)
        # "...ancient mathematicians faced a difficult geometry problem..."
        # Move ruler to touch the top of the circle
        # Ruler height is 0.8, so center to bottom is 0.4. Circle radius is 2.5.
        # Target Y for ruler center = 2.5 + 0.4 = 2.9
        self.play(
            ruler.animate.move_to(UP * 2.9),
            run_time=1.5,
            rate_func=smooth
        )
        # "...how to calculate the area of curved shapes, like circles, using only straight lines."
        # Rotate ruler back and forth to show it cannot conform to the curve
        # Pivot point is the top of the circle (UP * 2.5)
        contact_point = UP * 2.5
        self.play(
            Rotate(ruler, angle=-PI/8, about_point=contact_point),
            run_time=1.5,
            rate_func=smooth
        )
        self.play(
            Rotate(ruler, angle=PI/4, about_point=contact_point),
            run_time=1.5,
            rate_func=smooth
        )
        self.play(
            Rotate(ruler, angle=-PI/8, about_point=contact_point), # Return to horizontal
            run_time=1.5,
            rate_func=smooth
        )
        # Part 3: The Realization/Question (8.5s - 12.62s)
        # The ruler fails, fade it out and emphasize the area
        self.play(
            FadeOut(ruler, shift=UP),
            circle.animate.set_fill(BLUE_E, opacity=0.5),
            Write(question_mark),
            run_time=2.0,
            rate_func=smooth
        )
        # Hold for narration to finish
        self.wait(2.12)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 12.62
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
