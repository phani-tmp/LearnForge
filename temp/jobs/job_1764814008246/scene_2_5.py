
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
        # Scene: Transformer vs RNN Performance and Parallelization
        # Duration: ~14.228 seconds
        # 1. SETUP & TITLES
        title_rnn = Text("RNN: Sequential", font_size=24, color=GREY).move_to(LEFT * 3 + UP * 2.5)
        title_trans = Text("Transformer: Parallel", font_size=24, color=BLUE).move_to(RIGHT * 3 + UP * 2.5)
        # 2. VISUALS: PROCESSING COMPARISON
        # Create RNN visual (Left): A sequence of blocks
        rnn_blocks = VGroup(*[
            Square(side_length=0.6, color=GREY).set_opacity(0.5)
            for _ in range(5)
        ]).arrange(RIGHT, buff=0.2).next_to(title_rnn, DOWN)
        # Create Transformer visual (Right): A stack of blocks (batch)
        trans_blocks = VGroup(*[
            Square(side_length=0.6, color=BLUE).set_opacity(0.5)
            for _ in range(5)
        ]).arrange(RIGHT, buff=0.2).next_to(title_trans, DOWN)
        # Initial state: Outlines only or faded
        rnn_blocks.set_fill(opacity=0)
        trans_blocks.set_fill(opacity=0)
        self.play(Write(title_rnn), Write(title_trans), run_time=1.0)
        self.add(rnn_blocks, trans_blocks)
        # ANIMATION: SEQUENTIAL VS PARALLEL (0s - 5s)
        # RNN fills one by one (slow)
        # Transformer fills all at once (fast)
        # Highlight colors
        rnn_fill_color = RED
        trans_fill_color = TEAL
        # Animate Transformer instantly
        self.play(
            trans_blocks.animate.set_fill(trans_fill_color, opacity=0.8),
            run_time=0.5
        )
        # Add a checkmark or indicator for Transformer done
        trans_done = Text("Done!", font_size=20, color=GREEN).next_to(trans_blocks, DOWN)
        self.play(FadeIn(trans_done), run_time=0.3)
        # Animate RNN sequentially (while Transformer is already sitting there)
        for block in rnn_blocks:
            self.play(block.animate.set_fill(rnn_fill_color, opacity=0.8), run_time=0.4)
        rnn_done = Text("Done...", font_size=20, color=GREY).next_to(rnn_blocks, DOWN)
        self.play(FadeIn(rnn_done), run_time=0.5)
        # 3. TRANSITION TO GRAPH (5s - 7s)
        # Clear previous elements
        self.play(
            FadeOut(VGroup(title_rnn, title_trans, rnn_blocks, trans_blocks, trans_done, rnn_done)),
            run_time=1.0
        )
        # 4. VISUALS: PERFORMANCE GRAPH (7s - 11s)
        # Axes
        axes_origin = DL * 2 + LEFT
        x_axis = Line(start=axes_origin, end=axes_origin + RIGHT * 6, color=WHITE)
        y_axis = Line(start=axes_origin, end=axes_origin + UP * 4, color=WHITE)
        x_label = Text("Training Time", font_size=18).next_to(x_axis, DOWN)
        y_label = Text("BLEU Score (Quality)", font_size=18).next_to(y_axis, LEFT).rotate(90 * DEGREES)
        graph_group = VGroup(x_axis, y_axis, x_label, y_label)
        self.play(Create(graph_group), run_time=1.0)
        # Curves
        # Old SOTA (RNN Ensemble) - Slow rise, plateaus lower
        curve_old = CubicBezier(
            axes_origin,
            axes_origin + RIGHT * 2 + UP * 0.5,
            axes_origin + RIGHT * 4 + UP * 1.5,
            axes_origin + RIGHT * 6 + UP * 1.8
        ).set_color(RED)
        # Transformer - Fast rise, plateaus higher
        curve_new = CubicBezier(
            axes_origin,
            axes_origin + RIGHT * 1 + UP * 1.5,
            axes_origin + RIGHT * 3 + UP * 3.0,
            axes_origin + RIGHT * 6 + UP * 3.5
        ).set_color(TEAL)
        label_old = Text("Previous SOTA", font_size=16, color=RED).next_to(curve_old.get_end(), RIGHT)
        label_new = Text("Transformer", font_size=16, color=TEAL).next_to(curve_new.get_end(), RIGHT)
        # Animate curves drawing
        self.play(
            Create(curve_old, run_time=3),
            Create(curve_new, run_time=2.5), # Transformer finishes faster
        )
        self.play(FadeIn(label_old), FadeIn(label_new), run_time=0.5)
        # 5. HIGHLIGHTS (11s - 14.2s)
        # Display key benefits
        h1 = Text("Faster Training", font_size=32, color=YELLOW).move_to(UP * 2.5 + LEFT * 2)
        h2 = Text("Higher Quality", font_size=32, color=YELLOW).next_to(h1, DOWN, aligned_edge=LEFT)
        h3 = Text("State-of-the-Art", font_size=32, color=GREEN).next_to(h2, DOWN, aligned_edge=LEFT)
        highlights = VGroup(h1, h2, h3).shift(RIGHT * 1) # Adjust position to not overlap graph too much
        self.play(Write(h1), run_time=0.8)
        self.play(Write(h2), run_time=0.8)
        self.play(Write(h3), run_time=0.8)
        self.wait(1.5)
        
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
