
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
        # Setup the scene elements
        # Left side: Matrix visualization
        # Right side: Graph visualization
        # 1. Define Matrix Data (Using Text, no Text)
        # Raw scores (Large numbers)
        raw_text_1 = Text("80", font_size=36).move_to(3 * LEFT + 1 * UP)
        raw_text_2 = Text("-90", font_size=36).move_to(1 * LEFT + 1 * UP)
        raw_text_3 = Text("45", font_size=36).move_to(3 * LEFT + 1 * DOWN)
        raw_text_4 = Text("120", font_size=36).move_to(1 * LEFT + 1 * DOWN)
        raw_group = VGroup(raw_text_1, raw_text_2, raw_text_3, raw_text_4)
        raw_label = Text("Raw Scores", font_size=24, color=RED).next_to(raw_group, UP)
        # Scaled scores (Small numbers)
        scaled_text_1 = Text("8.0", font_size=36).move_to(3 * LEFT + 1 * UP)
        scaled_text_2 = Text("-9.0", font_size=36).move_to(1 * LEFT + 1 * UP)
        scaled_text_3 = Text("4.5", font_size=36).move_to(3 * LEFT + 1 * DOWN)
        scaled_text_4 = Text("12.0", font_size=36).move_to(1 * LEFT + 1 * DOWN)
        scaled_group = VGroup(scaled_text_1, scaled_text_2, scaled_text_3, scaled_text_4)
        scaled_label = Text("Scaled Scores", font_size=24, color=GREEN).next_to(scaled_group, UP)
        # Division symbol text
        div_text = Text("/ sqrt(d_k)", font_size=28, color=YELLOW).next_to(raw_group, RIGHT)
        # 2. Define Graph Elements (Right side)
        # Axes for Softmax/Gradient visualization
        ax = Axes(
            x_range=[-6, 6, 2],
            y_range=[0, 1.2, 0.5],
            x_length=5,
            y_length=3,
            axis_config={"include_tip": True, "color": GREY}
        ).to_edge(RIGHT, buff=1.0)
        # Sigmoid curve (representing Softmax saturation)
        def sigmoid(x):
            return 1 / (1 + np.exp(-x))
        curve = ax.plot(sigmoid, color=BLUE, x_range=[-6, 6])
        graph_label = Text("Softmax Saturation", font_size=24).next_to(ax, UP)
        # Dots and Tangent Lines
        # "Bad" state (Large input -> Flat gradient)
        x_bad = 5
        y_bad = sigmoid(x_bad)
        dot_bad = Dot(ax.c2p(x_bad, y_bad), color=RED)
        line_bad = Line(
            start=ax.c2p(x_bad - 1, y_bad),
            end=ax.c2p(x_bad + 1, y_bad),
            color=RED
        )
        text_bad = Text("Zero Gradient", font_size=20, color=RED).next_to(dot_bad, LEFT)
        # "Good" state (Scaled input -> Steep gradient)
        x_good = 1
        y_good = sigmoid(x_good)
        dot_good = Dot(ax.c2p(x_good, y_good), color=GREEN)
        # Calculate tangent slope roughly for visual
        slope_good = sigmoid(x_good) * (1 - sigmoid(x_good))
        angle_good = np.arctan(slope_good)
        line_good = Line(
            start=ax.c2p(x_good - 0.5, y_good - 0.5*slope_good),
            end=ax.c2p(x_good + 0.5, y_good + 0.5*slope_good),
            color=GREEN
        )
        text_good = Text("Steep Gradient", font_size=20, color=GREEN).next_to(dot_good, UL)
        # ANIMATION SEQUENCE (Total ~14.25s)
        # 0s - 3s: Intro Matrix and Narration Start
        self.play(
            Write(raw_group),
            FadeIn(raw_label),
            run_time=2
        )
        self.wait(1)
        # 3s - 6s: Scaling Operation
        self.play(FadeIn(div_text, shift=LEFT), run_time=1)
        self.play(
            ReplacementTransform(raw_group, scaled_group),
            ReplacementTransform(raw_label, scaled_label),
            FadeOut(div_text),
            run_time=2
        )
        # 6s - 10s: Show Graph and "Bad" State (Large values)
        self.play(
            Create(ax),
            Create(curve),
            Write(graph_label),
            run_time=2
        )
        # Show that large inputs (like the raw scores) land in flat regions
        self.play(
            FadeIn(dot_bad),
            Create(line_bad),
            Write(text_bad),
            run_time=2
        )
        # 10s - 14.25s: Move to "Good" State (Scaled values)
        # Transform the "Bad" dot/line to "Good" dot/line
        self.play(
            ReplacementTransform(dot_bad, dot_good),
            ReplacementTransform(line_bad, line_good),
            ReplacementTransform(text_bad, text_good),
            run_time=3
        )
        self.wait(1.25)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 14.252
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
