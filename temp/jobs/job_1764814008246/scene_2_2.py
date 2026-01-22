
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
        # Setup the scene layout
        divider = Line(UP * 4, DOWN * 4, color=WHITE)
        left_zone = Rectangle(width=7, height=8).move_to(LEFT * 3.5)
        right_zone = Rectangle(width=7, height=8).move_to(RIGHT * 3.5)
        # ---------------- LEFT SIDE: SEQUENTIAL RNN ----------------
        # Create RNN nodes (squares)
        rnn_nodes = VGroup(*[
            Square(side_length=1.0, color=BLUE, stroke_width=4)
            for _ in range(4)
        ])
        rnn_nodes.arrange(RIGHT, buff=0.8).move_to(LEFT * 3.5)
        # Create connections (arrows) between nodes
        rnn_arrows = VGroup()
        for i in range(3):
            start = rnn_nodes[i].get_right()
            end = rnn_nodes[i+1].get_left()
            # Create arrow
            arrow = Arrow(start, end, buff=0.1, color=GREY, max_tip_length_to_length_ratio=0.15)
            rnn_arrows.add(arrow)
        rnn_group = VGroup(rnn_nodes, rnn_arrows)
        rnn_label = Text("Sequential Processing", font_size=24, color=BLUE).next_to(rnn_nodes, UP)
        # ---------------- RIGHT SIDE: GPU CLUSTER ----------------
        # Create a grid of GPU representations
        gpu_units = VGroup(*[
            Rectangle(width=1.2, height=0.8, color=GREY, fill_opacity=0.2, stroke_width=2)
            for _ in range(9)
        ])
        gpu_units.arrange_in_grid(rows=3, cols=3, buff=0.3).move_to(RIGHT * 3.5)
        gpu_label = Text("GPU Cluster", font_size=24, color=GREY).next_to(gpu_units, UP)
        idle_text = Text("IDLE / WAITING", font_size=36, color=YELLOW).move_to(gpu_units.get_center())
        idle_text.set_opacity(0) # Hidden initially
        # ---------------- BOTTLENECK VISUALS ----------------
        bottleneck_text = Text("BOTTLENECK", font_size=32, color=RED, weight="BOLD")
        bottleneck_text.next_to(rnn_arrows, DOWN, buff=0.2)
        bottleneck_box = Rectangle(width=5, height=1.5, color=RED).move_to(rnn_arrows.get_center())
        # ---------------- ANIMATION SEQUENCE (approx 14.4s) ----------------
        # 1. Setup Scene (2s)
        self.play(
            Create(divider),
            FadeIn(rnn_nodes),
            FadeIn(rnn_arrows),
            Write(rnn_label),
            FadeIn(gpu_units),
            Write(gpu_label),
            run_time=2
        )
        # 2. Sequential Processing Animation with Idle GPUs (6s)
        # We animate the RNN nodes filling up one by one to show dependency
        # While pulsing the "IDLE" text on the right
        # Show IDLE text appearing
        self.play(FadeIn(idle_text), run_time=0.5)
        for i in range(4):
            # Animate current node processing (fill with color)
            self.play(
                rnn_nodes[i].animate.set_fill(BLUE, opacity=0.8),
                run_time=0.5
            )
            # If not the last node, animate the data moving to the next
            if i < 3:
                # Highlight the connection arrow to show dependency
                self.play(
                    rnn_arrows[i].animate.set_color(YELLOW).set_stroke(width=6),
                    Flash(rnn_arrows[i], color=YELLOW, line_length=0.2),
                    idle_text.animate.scale(1.1).set_color(RED_B), # Emphasize waiting
                    run_time=0.8
                )
                # Reset text scale slightly
                self.play(
                    idle_text.animate.scale(1/1.1).set_color(YELLOW),
                    rnn_arrows[i].animate.set_color(GREY).set_stroke(width=4), # connection cools down
                    run_time=0.2
                )
        # 3. Reveal the Bottleneck (3s)
        # Highlight the sequential nature as the problem
        self.play(
            rnn_arrows.animate.set_color(RED),
            Create(bottleneck_box),
            Write(bottleneck_text),
            idle_text.animate.set_text("CANNOT PARALLELIZE").set_color(RED),
            run_time=2
        )
        # 4. Emphasis and Hold (3.4s)
        # Show the contrast: Left is slow/linear, Right is wasted potential
        self.play(
            gpu_units.animate.set_stroke(color=RED, width=3),
            Flash(bottleneck_text, color=RED, flash_radius=1.5),
            run_time=1.4
        )
        self.wait(2)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 14.396
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
