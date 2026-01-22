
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
        # Header setup
        header = Text("SLO 2: The Transformer Proposa", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Setup main groups
        rnn_group = VGroup()
        cnn_group = VGroup()
        # --- PART 1: The Old Ways (RNN & CNN) ---
        # Create RNN Visualization (Sequential Chain)
        rnn_nodes = VGroup(*[Circle(radius=0.3, color=BLUE, fill_opacity=0.5) for _ in range(5)])
        rnn_nodes.arrange(RIGHT, buff=0.5)
        rnn_arrows = VGroup()
        for i in range(4):
            arrow = Arrow(start=rnn_nodes[i].get_right(), end=rnn_nodes[i+1].get_left(), buff=0.1, color=WHITE)
            rnn_arrows.add(arrow)
        rnn_label = Text("Recurrence", font_size=24, color=BLUE).next_to(rnn_nodes, UP)
        rnn_group.add(rnn_nodes, rnn_arrows, rnn_label)
        rnn_group.move_to(LEFT * 3.5)
        # Create CNN Visualization (Sliding Window)
        cnn_grid = VGroup(*[Square(side_length=0.6, color=GREEN, fill_opacity=0.3) for _ in range(9)])
        cnn_grid.arrange_in_grid(rows=1, cols=9, buff=0.1)
        # Create a sliding window highlight
        window = Rectangle(width=2.0, height=0.8, color=YELLOW, stroke_width=4)
        window.move_to(cnn_grid[1].get_center())
        cnn_label = Text("Convolution", font_size=24, color=GREEN).next_to(cnn_grid, UP)
        cnn_group.add(cnn_grid, window, cnn_label)
        cnn_group.move_to(RIGHT * 3.5)
        # Animate Introduction (approx 6s)
        self.play(
            FadeIn(rnn_group, shift=UP),
            FadeIn(cnn_group, shift=UP),
            run_time=1.5
        )
        # Animate the mechanics
        # RNN: Sequential pulse
        pulse_dot = Dot(color=YELLOW).move_to(rnn_nodes[0])
        self.add(pulse_dot)
        rnn_anim = MoveAlongPath(pulse_dot, Line(rnn_nodes[0].get_center(), rnn_nodes[-1].get_center()), run_time=3, rate_func=linear)
        # CNN: Sliding window
        # FIX: Corrected method chaining syntax for rate_func (was assignment =linear, now call (linear))
        cnn_anim = window.animate.move_to(cnn_grid[-2].get_center()).set_run_time(3).set_rate_func(linear)
        self.play(rnn_anim, cnn_anim)
        self.remove(pulse_dot)
        self.wait(0.5)
        # --- PART 2: The Transformation (To Vectors) ---
        # Create 10 vertical column vectors (Rectangles) representing tokens
        tokens = VGroup()
        for i in range(10):
            # Visualizing a vector as a stack of small blocks or a tall rect
            vec = Rectangle(width=0.4, height=2.5, color=BLUE, fill_opacity=1, stroke_color=WHITE, stroke_width=2)
            tokens.add(vec)
        tokens.arrange(RIGHT, buff=0.8)
        tokens.move_to(ORIGIN + DOWN * 0.5)
        # Labels for tokens
        token_labels = VGroup()
        for i, token in enumerate(tokens):
            lbl = Text(str(i+1), font_size=20).next_to(token, DOWN)
            token_labels.add(lbl)
        # Transform RNN and CNN into the static Token sequence
        # This represents dispensing with recurrence/convolution for a static set
        self.play(
            ReplacementTransform(rnn_group, tokens[:5]),
            ReplacementTransform(cnn_group, tokens[5:]),
            FadeIn(token_labels),
            run_time=2.5
        )
        # Add title for the new architecture
        title = Text("Attention Mechanism", font_size=36, color=YELLOW).
        
        # Dynamic Duration Hold
        # We wait for the specific audio duration passed by the engine
        self.wait(22.336)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
