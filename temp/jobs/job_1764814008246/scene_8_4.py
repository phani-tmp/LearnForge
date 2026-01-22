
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

class MyScene(MovingCameraScene):
    def construct(self):
        # NO HEADER - Handled by UI
        
        # Main Content
        # 1. Setup the Coordinate System and Function
        # We use a Sigmoid-like shape to represent the saturation of Softmax/Activation
        axes = Axes(
            x_range=[-4, 8, 1],
            y_range=[-0.2, 1.2, 0.5],
            x_length=12,
            y_length=6,
            axis_config={"include_numbers": False, "color": GREY},
            tips=False
        )
        def sigmoid(x):
            return 1 / (1 + np.exp(-x))
        curve = axes.plot(sigmoid, color=BLUE, stroke_width=5)
        # 2. Define the "Extreme Edge" Data Point
        # A point far to the right where the gradient is vanishingly small
        x_val = 6.0
        y_val = sigmoid(x_val)
        data_point = Dot(color=YELLOW, radius=0.15).move_to(axes.c2p(x_val, y_val))
        # Labels
        curve_text = Text("Activation Curve", font_size=24, color=BLUE).next_to(curve, UP, buff=0.2).shift(LEFT*2)
        point_text = Text("Extreme Edge Input", font_size=24, color=YELLOW).next_to(data_point, DL, buff=0.2)
        # Grouping for easy manipulation
        plot_group = VGroup(axes, curve, data_point, curve_text, point_text)
        # --------------------------
        # ANIMATION SEQUENCE (~12s)
        # --------------------------
        # 1. Initial Scene: Show the curve and the point (0s - 3s)
        self.play(Create(axes), Create(curve), run_time=1.5)
        self.play(FadeIn(data_point), Write(point_text), Write(curve_text), run_time=1.5)
        # 2. Zoom Effect (3s - 5.5s)
        # We simulate a camera zoom by scaling the group up around the data point
        # and shifting it to the center of the screen.
        zoom_factor = 6.0
        # We want the data_point to end up at ORIGIN
        shift_vec = ORIGIN - data_point.get_center()
        # We scale about the data point so it stays relative, then move that point to center
        self.play(
            plot_group.animate.scale(zoom_factor, about_point=data_point.get_center()).shift(shift_vec),
            FadeOut(curve_text), # Fade out labels that would fly off-screen
            FadeOut(point_text),
            run_time=2.5
        )
        # 3. The Tangent Line (5.5s - 8s)
        # At this zoom level, the curve looks like a flat line.
        # We draw a red tangent line to emphasize the slope is zero.
        tangent_line = Line(LEFT*3, RIGHT*3, color=RED, stroke_width=6).move_to(ORIGIN) 
        # Note: ORIGIN is now where the data_point is.
        slope_text = Text("Slope ≈ 0", font_size=36, color=RED).next_to(tangent_line, UP, buff=0.5)
        self.play(Create(tangent_line), run_time=1.5)
        self.play(Write(slope_text), run_time=1.0)
        # 4. The Vanishing Gradient (8s - 12s)
        # Represent the learning signal as a Green Arrow that tries to move but shrinks
        gradient_arrow = Arrow(start=ORIGIN, end=RIGHT*2.5, color=GREEN, buff=0, stroke_width=8)
        gradient_label = Text("Gradient Signal", font_size=32, color=GREEN).next_to(gradient_arrow, DOWN, buff=0.2)
        self.play(GrowArrow(gradient_arrow), FadeIn(gradient_label), run_time=1.0)
        # Narration: "Gradients become vanishingly small..."
        # Shrink the arrow to a tiny dot/nothing
        self.play(
            gradient_arrow.animate.scale(0, about_point=ORIGIN),
            FadeOut(gradient_label),
            FadeOut(slope_text),
            run_time=2.5,
            rate_func=linear
        )
        self.wait(0.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 11.924
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
