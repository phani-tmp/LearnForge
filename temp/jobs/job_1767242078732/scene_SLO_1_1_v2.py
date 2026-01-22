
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
                The error log indicates a system-level issue (docker: Cannot connect to the Docker daemon), meaning the Docker application is not running on the host machine. The provided Python code for Manim is actually syntactically correct and uses valid Manim Community (v0.18.1) constructs.
        However, to ensure the code is clean and ready to run once the environment issue is resolved, here is the corrected inner code block (unindented for the construct method).
        # Scene 1: Ancient Origins: The Method of Exhaustion and Archimedes - Part 1
        # Total duration: ~15.5 seconds
        # 1. Define the main "Mystery" object (Circle)
        main_circle = Circle(radius=2.0, color=GOLD, stroke_width=6)
        main_circle.move_to(ORIGIN)
        # 2. Define the "Known" objects (Square and Triangle)
        square = Square(side_length=1.5, color=BLUE, fill_opacity=0.2, fill_color=BLUE)
        triangle = Triangle(color=GREEN, fill_opacity=0.2, fill_color=GREEN).scale(1.2)
        # Group and arrange polygons
        known_shapes = VGroup(square, triangle).arrange(DOWN, buff=1.5)
        known_shapes.to_edge(LEFT, buff=2.0)
        # Define formulas and checkmarks using MathTex
        label_sq = MathTex(r"A = s^2", color=BLUE).next_to(square, RIGHT)
        label_tri = MathTex(r"A = \frac{1}{2}bh", color=GREEN).next_to(triangle, RIGHT)
        check_sq = MathTex(r"\checkmark", color=BLUE, font_size=48).next_to(label_sq, RIGHT)
        check_tri = MathTex(r"\checkmark", color=GREEN, font_size=48).next_to(label_tri, RIGHT)
        # Group text elements
        text_group = VGroup(label_sq, label_tri, check_sq, check_tri)
        # Define the question mark
        q_mark = MathTex("?", font_size=96, color=GOLD)
        q_mark.move_to(ORIGIN)
        # --- ANIMATION SEQUENCE ---
        # Narration: "Long before the formal invention of calculus..."
        # Action: Circle appears in center.
        self.play(
            Create(main_circle),
            run_time=2.5,
            rate_func=smooth
        )
        self.wait(1.0)
        # Narration: "...ancient mathematicians faced a significant challenge."
        # Action: Shift circle to the right to make space for the "knowns".
        self.play(
            main_circle.animate.shift(RIGHT * 3),
            run_time=2.0,
            rate_func=smooth
        )
        # Narration: "They could easily calculate the area of shapes with straight edges, like squares and triangles..."
        # Action: Fade in the polygons on the left.
        self.play(
            FadeIn(known_shapes, shift=RIGHT),
            run_time=1.5,
            rate_func=linear
        )
        # Action: Write formulas and checkmarks indicating knowledge.
        self.play(
            Write(label_sq),
            Write(label_tri),
            run_time=1.5,
            rate_func=linear
        )
        self.play(
            FadeIn(check_sq, scale=0.5),
            FadeIn(check_tri, scale=0.5),
            run_time=1.0,
            rate_func=smooth
        )
        # Narration: "...but curved shapes like circles remained a mystery."
        # Action: Fade out known shapes, center the circle, show question mark.
        self.play(
            FadeOut(known_shapes),
            FadeOut(text_group),
            main_circle.animate.move_to(ORIGIN),
            run_time=2.0,
            rate_func=smooth
        )
        self.play(
            Write(q_mark),
            main_circle.animate.set_fill(GOLD, opacity=0.1),
            run_time=1.5,
            rate_func=smooth
        )
        self.wait(2.4)
        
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
