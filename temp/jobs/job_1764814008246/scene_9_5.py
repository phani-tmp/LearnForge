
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
        # Create initial output heads (vectors)
        # Represented as vertical column vectors
        head_1 = Rectangle(height=1.5, width=0.4, fill_color=BLUE, fill_opacity=0.8, color=WHITE)
        head_2 = Rectangle(height=1.5, width=0.4, fill_color=GREEN, fill_opacity=0.8, color=WHITE)
        head_3 = Rectangle(height=1.5, width=0.4, fill_color=YELLOW, fill_opacity=0.8, color=WHITE)
        head_4 = Rectangle(height=1.5, width=0.4, fill_color=RED, fill_opacity=0.8, color=WHITE)
        # Initial positioning: Spread out horizontally
        heads_group = VGroup(head_1, head_2, head_3, head_4).arrange(RIGHT, buff=1)
        heads_group.move_to(ORIGIN)
        # Labels for heads (optional, but good for clarity)
        # Using Text as per constraints (No Text)
        h1_label = Text("H1", font_size=16).next_to(head_1, UP)
        h2_label = Text("H2", font_size=16).next_to(head_2, UP)
        h3_label = Text("H3", font_size=16).next_to(head_3, UP)
        h4_label = Text("H4", font_size=16).next_to(head_4, UP)
        labels_group = VGroup(h1_label, h2_label, h3_label, h4_label)
        # 1. Show the separate heads
        self.play(
            FadeIn(heads_group, shift=UP),
            Write(labels_group),
            run_time=2
        )
        self.wait(0.5)
        # 2. Concatenation Animation
        # Target: Stacked vertically to form one long vector
        # Note: Usually concatenation of heads in diagrams is vertical stacking to make a tall vector
        # or horizontal if we consider them row vectors. 
        # Visual plan said "Long block". Let's stack them vertically to create a tall vector on the LEFT.
        target_head_1 = head_1.copy()
        target_head_2 = head_2.copy()
        target_head_3 = head_3.copy()
        target_head_4 = head_4.copy()
        concat_vector = VGroup(target_head_1, target_head_2, target_head_3, target_head_4)
        concat_vector.arrange(DOWN, buff=0)
        concat_vector.move_to(LEFT * 4)
        concat_label = Text("Concatenate", font_size=24, color=WHITE)
        concat_label.next_to(concat_vector, UP, buff=0.5)
        # Animate moving distinct heads into the stacked formation
        self.play(
            ReplacementTransform(heads_group, concat_vector),
            FadeOut(labels_group),
            run_time=2.5
        )
        self.play(Write(concat_label), run_time=1)
        # 3. Introduce Output Weights Matrix (W_O)
        # A grid-like rectangle in the center
        matrix_rect = Rectangle(height=6, width=3, color=WHITE, fill_color=GREY, fill_opacity=0.2)
        matrix_grid = VGroup()
        # Create a simple grid look
        for i in range(1, 6):
            line = Line(start=matrix_rect.get_left() + UP * (3 - i), end=matrix_rect.get_right() + UP * (3 - i))
            line.set_stroke(width=1, opacity=0.3)
            matrix_grid.add(line)
        for i in range(1, 3):
            line = Line(start=matrix_rect.get_top() + RIGHT * (1.5 - i), end=matrix_rect.get_bottom() + RIGHT * (1.5 - i))
            line.set_stroke(width=1, opacity=0.3)
            matrix_grid.add(line)
        matrix_group = VGroup(matrix_rect, matrix_grid).move_to(ORIGIN)
        matrix_label = Text("Output Weights (W_O)", font_size=24).next_to(matrix_group, UP)
        self.play(
            FadeIn(matrix_group),
            Write(matrix_label),
            run_time=2
        )
        # 4. The Linear Transformation / Projection
        # The concatenated vector moves into the matrix, and a new vector emerges
        final_vector = Rectangle(height=6, width=0.5, fill_color=TEAL, fill_opacity=1, color=WHITE)
        final_vector.move_to(RIGHT * 4)
        final_label = Text("Unified Representation", font_size=20, color=TEAL).next_to(final_vector, UP)
        # Animation:
        # 1. Copy of concat vector moves to matrix
        # 2. Flash on matrix
        # 3. Final vector emerges
        moving_vec = concat_vector.copy()
        self.play(
            moving_vec.animate.move_to(matrix_group.get_center()),
            run_time=2
        )
        # Flash effect to symbolize computation
        self.play(
            moving_vec.animate.set_opacity(0),
            matrix_rect.animate.set_fill(WHITE, opacity=0.5),
            run_time=0.5
        )
        self.play(
            matrix_rect.animate.set_fill(GREY, opacity=0.2),
            run_time=0.5
        )
        # Produce final output
        self.play(
            ReplacementTransform(VGroup(moving_vec), final_vector),
            Write(final_label),
            run_time=2
        )
        # Cleanup text for clean final shot
        self.play(
            FadeOut(concat_label),
            FadeOut(matrix_label),
            run_time=1
        )
        self.wait(1.3)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 14.3
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
