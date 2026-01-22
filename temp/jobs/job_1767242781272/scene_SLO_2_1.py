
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
                # Setup the coordinate system and curve
        axes = Axes(
            x_range=[-1, 5, 1],
            y_range=[-2, 6, 1],
            x_length=7,
            y_length=5,
            axis_config={"color": GREY, "include_numbers": False},
        ).shift(DOWN * 0.5)
        axis_labels = axes.get_axis_labels(x_label="x", y_label="y")
        # Define the function: f(x) = 0.3x^2 + 0.5 (Simple parabola for clear tangent visual)
        def func(x):
            return 0.3 * x**2 + 0.5
        # Create the curve
        curve = axes.plot(func, color=BLUE, x_range=[-1, 4.5])
        curve_label = MathTex(r"y = f(x)", color=BLUE).next_to(curve, UP + RIGHT)
        # Title
        title = MathTex(r"\text{The Problem of Tangents}", font_size=40).to_edge(UP)
        subtitle = MathTex(r"\text{Find slope at } P", font_size=32, color=GREY).next_to(title, DOWN)
        # Setup Points and Secant Line
        # Fixed point P at x = 1
        x_p = 1.5
        point_p = Dot(color=RED).move_to(axes.c2p(x_p, func(x_p)))
        label_p = MathTex("P").next_to(point_p, UP + LEFT, buff=0.1)
        # Moving point Q, initially at x = 3.5
        x_q_tracker = ValueTracker(3.5)
        # Dynamic Point Q
        point_q = always_redraw(lambda: Dot(color=RED).move_to(
            axes.c2p(x_q_tracker.get_value(), func(x_q_tracker.get_value()))
        ))
        # Dynamic Label Q
        label_q = always_redraw(lambda: MathTex("Q").next_to(point_q, UP + RIGHT, buff=0.1))
        # Dynamic Secant Line
        secant_line = always_redraw(lambda: axes.get_secant_slope_group(
            x=x_p,
            graph=curve,
            dx=x_q_tracker.get_value() - x_p,
            secant_line_color=YELLOW,
            secant_line_length=10 # Make it look infinite
        ).secant_line) # Extract just the line part from the group
        # Animation Sequence
        # Time: 0s - 3s: Setup
        self.play(
            Write(title),
            Create(axes),
            Create(axis_labels),
            run_time=1.5,
            rate_func=smooth
        )
        self.play(
            Create(curve),
            Write(curve_label),
            run_time=1.5,
            rate_func=smooth
        )
        # Time: 3s - 5s: Introduce Problem (Points P and Q)
        self.play(
            FadeIn(point_p),
            Write(label_p),
            FadeIn(point_q),
            Write(label_q),
            Write(subtitle),
            run_time=1.5
        )
        self.play(Create(secant_line), run_time=1.0)
        # Time: 5s - 10s: The Limiting Process (Q approaches P)
        # We move x_q very close to x_p but not exactly equal to avoid division by zero in slope calc
        self.play(
            x_q_tracker.animate.set_value(x_p + 0.01),
            run_time=5.0,
            rate_func=linear # Linear to show steady approach
        )
        # Time: 10s - 13.3s: Transformation to Tangent
        # Change color to indicate it is now a tangent
        tangent_line = axes.get_secant_slope_group(
            x=x_p,
            graph=curve,
            dx=0.001,
            secant_line_color=GREEN,
            secant_line_length=10
        ).secant_line
        slope_text = MathTex(r"\text{Tangent Slope}", color=GREEN, font_size=32).next_to(point_p, DOWN + RIGHT)
        self.play(
            ReplacementTransform(secant_line, tangent_line),
            FadeOut(point_q), # Q merges into P
            FadeOut(label_q),
            Write(slope_text),
            run_time=2.0,
            rate_func=smooth
        )
        self.wait(1.3)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 13.292
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
