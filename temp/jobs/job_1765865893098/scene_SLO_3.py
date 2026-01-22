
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
        # Setup the axes manually to avoid LaTeX dependencies in standard Axes()
        x_axis = Arrow(start=DL + LEFT, end=DR + RIGHT, color=WHITE).shift(DOWN * 2)
        y_axis = Arrow(start=DL + LEFT + DOWN * 2, end=UL + LEFT + UP * 0.5, color=WHITE)
        origin_point = x_axis.get_start()
        x_label = Text("Next Word Options", font_size=24).next_to(x_axis, DOWN)
        y_label = Text("Probability", font_size=24).next_to(y_axis, UP).shift(LEFT)
        y_max_marker = Line(start=ORIGIN, end=LEFT*0.2).move_to(origin_point + UP * 5)
        y_max_text = Text("1.0", font_size=20).next_to(y_max_marker, LEFT)
        axes_group = VGroup(x_axis, y_axis, x_label, y_label, y_max_marker, y_max_text)
        # Data setup
        words = ["the", "eat", "cat", "run", "sky"]
        probs = [0.1, 0.05, 0.35, 0.4, 0.1] # "cat" is target, but "run" has higher prob currently
        target_index = 2 # "cat"
        max_height = 5.0 # Represents probability 1.0
        bars = VGroup()
        labels = VGroup()
        # Create bars and labels
        for i, (word, prob) in enumerate(zip(words, probs)):
            # Calculate bar height relative to max_height (prob 1.0 = 5 units)
            bar_height = prob * max_height
            bar = Rectangle(width=1.0, height=bar_height, color=BLUE, fill_opacity=0.8)
            # Position: Start at origin, shift right based on index, align bottom to x-axis
            bar.move_to(origin_point + RIGHT * (1.5 * i + 1.5) + UP * (bar_height / 2))
            label = Text(word, font_size=24).next_to(bar, DOWN, buff=0.2)
            bars.add(bar)
            labels.add(label)
        # Animation 1: Setup (0.0s - 4.0s)
        # "To measure how smart the model is, we use loss functions like Cross-Entropy."
        self.play(Create(axes_group), run_time=1.5)
        self.play(
            LaggedStart(
                *[GrowFromEdge(bar, DOWN) for bar in bars],
                lag_ratio=0.1
            ),
            Write(labels),
            run_time=2.5
        )
        # Animation 2: Highlight Target (4.0s - 8.0s)
        # "This metric mathematically calculates the distance between the model's predicted probability..."
        target_bar = bars[target_index]
        target_label = labels[target_index]
        # Dim other bars
        other_bars = VGroup(*[b for j, b in enumerate(bars) if j != target_index])
        other_labels = VGroup(*[l for j, l in enumerate(labels) if j != target_index])
        self.play(
            other_bars.animate.set_fill(opacity=0.2).set_color(GREY),
            other_labels.animate.set_opacity(0.5),
            target_bar.animate.set_color(YELLOW), # Highlight target
            target_label.animate.set_color(YELLOW),
            run_time=2.0
        )
        # Show current probability text
        curr_prob = Text(f"P({words[target_index]}) = {probs[target_index]}", font_size=24, color=YELLOW)
        curr_prob.next_to(target_bar, UP)
        self.play(FadeIn(curr_prob), run_time=2.0)
        # Animation 3: Visualize Loss (8.0s - 12.74s)
        # "...and the actual target word."
        # The "Ideal" line (Probability = 1.0) for the target
        ideal_y = origin_point[1] + max_height
        ideal_line = DashedLine(
            start=target_bar.get_top() + UP * 0.1, # Just above current bar
            end=target_bar.get_center()[0] * RIGHT + ideal_y * UP, # Straight up to 1.0
            color=RED
        )
        # Adjust start/end to be strictly vertical coordinates
        ideal_line_start = [target_bar.get_center()[0], target_bar.get_top()[1], 0]
        ideal_line_end = [target_bar.get_center()[0], origin_point[1] + max_height, 0]
        ideal_line.put_start_and_end_on(ideal_line_start, ideal_line_end)
        # Brace or Arrow representing the gap
        loss_brace = Brace(ideal_line, direction=RIGHT, color=RED)
        loss_text = Text("Loss Gap", font_size=24, color=RED).next_to(loss_brace, RIGHT)
        loss_formula = Text("Loss = -ln(0.35)", font_size=24, color=RED).next_to(loss_text, DOWN)
        # Target marker at 1.0
        target_marker = Text("Target (1.0)", font_size=20, color=GREEN).move_to(ideal_line_end + UP * 0.3)
        self.play(
            Create(ideal_line),
            FadeIn(target_marker),
            run_time=1.5
        )
        self.play(
            GrowFromCenter(loss_brace),
            Write(loss_text),
            run_time=1.5
        )
        self.play(
            ReplacementTransform(curr_prob, loss_formula),
            run_time=1.74
        )
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 12.74
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
