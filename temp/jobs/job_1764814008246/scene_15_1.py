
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
        # Create the separator line
        separator = Line(UP * 3.5, DOWN * 3.5, color=GREY)
        # Headers
        title_seq = Text("Sequential (RNN)", font_size=36, color=BLUE).move_to(UP * 3 + LEFT * 3.5)
        title_par = Text("Parallel (Transformer)", font_size=36, color=GREEN).move_to(UP * 3 + RIGHT * 3.5)
        # Setup Left Side (Sequential) - Boxes representing words
        # Using VGroup for structure, but animating sequentially
        box_config = {"height": 1, "width": 1, "color": BLUE, "fill_opacity": 0.2}
        # FIX: Replaced Square with Rectangle to allow explicit 'height' and 'width' arguments
        # Square() internally sets height/width which conflicts when passing them in **kwargs
        left_squares = VGroup(*[Rectangle(**box_config) for _ in range(3)]).arrange(RIGHT, buff=0.5)
        left_squares.move_to(LEFT * 3.5)
        left_labels = VGroup(
            Text("A", font_size=36),
            Text("B", font_size=36),
            Text("C", font_size=36)
        )
        for label, square in zip(left_labels, left_squares):
            label.move_to(square.get_center())
        left_group = VGroup(left_squares, left_labels)
        # Setup Right Side (Parallel)
        right_squares = left_squares.copy().set_color(GREEN).move_to(RIGHT * 3.5)
        right_labels = left_labels.copy()
        for label, square in zip(right_labels, right_squares):
            label.move_to(square.get_center())
        right_group = VGroup(right_squares, right_labels)
        # Animation Section
        # 1. Setup Scene (1s)
        self.play(
            Create(separator),
            Write(title_seq),
            Write(title_par),
            run_time=1
        )
        # 2. Sequential Generation (Left) - Slow (4s)
        # Show one by one to simulate time steps
        for i in range(3):
            self.play(
                FadeIn(left_squares[i], scale=0.5),
                Write(left_labels[i]),
                run_time=0.8
            )
            self.wait(0.2)
        # 3. Parallel Input (Right) - Fast (2s)
        # Show all at once
        self.play(
            FadeIn(right_squares, shift=UP),
            Write(right_labels),
            run_time=1
        )
        self.wait(1)
        # 4. The "Cheating" Mechanism (4s)
        # Highlight the problem: Looking from "B" (current) to "C" (future)
        current_token = right_squares[1] # "B"
        future_token = right_squares[2]  # "C"
        # Create a curved arrow connecting them
        peek_arrow = Arrow(
            start=current_token.get_top(),
            end=future_token.get_top(),
            path_arc=-1.5,
            color=RED,
            buff=0.1
        )
        # Construct an Eye Icon
        sclera = Ellipse(width=0.8, height=0.4, color=WHITE, fill_opacity=1, stroke_color=BLACK)
        pupil = Circle(radius=0.15, color=BLACK, fill_opacity=1)
        eye = VGroup(sclera, pupil).move_to(peek_arrow.point_from_proportion(0.5)).shift(UP * 0.2)
        # Animate the look-ahead
        self.play(
            current_token.animate.set_stroke(YELLOW, width=6),
            Create(peek_arrow),
            run_time=1.5
        )
        self.play(
            FadeIn(eye, scale=0.2),
            pupil.animate.shift(RIGHT * 0.1), # Eye looks right
            run_time=1
        )
        self.wait(0.5)
        # 5. Warning Label (3s)
        warning_bg = Rectangle(width=4, height=1.2, color=RED, fill_opacity=0.9).move_to(right_squares.get_center())
        warning_text = Text("CHEATING / LEAKAGE", font_size=32, color=WHITE, weight="BOLD").move_to(warning_bg.get_center())
        warning_group = VGroup(warning_bg, warning_text)
        self.play(
            FadeIn(warning_group, shift=DOWN * 0.5),
            Flash(warning_group, color=RED, line_length=0.5),
            run_time=0.5
        )
        # Pulse the warning
        self.play(
            warning_group.animate.scale(1.1),
            run_time=0.5,
            rate_func=there_and_back
        )
        self.wait(2)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 14.036
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
