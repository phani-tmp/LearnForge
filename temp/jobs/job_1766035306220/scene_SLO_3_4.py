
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
        # Scene 3: Implementing De-coupled Rotary Positional Embeddings (RoPE) (k^R) - Part 4
        # Duration: ~11.564 seconds
        # Setup the scene elements
        # 1. Input h_t
        # 2. Matrix W_KR
        # 3. Vector k^R
        # 4. RoPE rotation visualization
        # 5. Equation
        # --- Visual Elements ---
        # 1. Input Vector Representation (h_t)
        input_box = Square(side_length=1.0, color=BLUE, fill_opacity=0.5)
        input_label = Text("h_t", font_size=24, color=WHITE).move_to(input_box.get_center())
        input_group = VGroup(input_box, input_label).move_to(LEFT * 5)
        # 2. Weight Matrix (W_KR)
        matrix_rect = Rectangle(width=1.5, height=2.5, color=GREEN, fill_opacity=0.2)
        matrix_grid = VGroup()
        for i in range(1, 3):
            matrix_grid.add(Line(matrix_rect.get_corner(DL) + RIGHT * i * 0.5, matrix_rect.get_corner(UL) + RIGHT * i * 0.5, color=GREEN, stroke_opacity=0.5))
        for i in range(1, 5):
            matrix_grid.add(Line(matrix_rect.get_corner(DL) + UP * i * 0.5, matrix_rect.get_corner(DR) + UP * i * 0.5, color=GREEN, stroke_opacity=0.5))
        matrix_label = Text("W_KR", font_size=24, color=GREEN_A).next_to(matrix_rect, UP, buff=0.1)
        matrix_group = VGroup(matrix_rect, matrix_grid, matrix_label).move_to(LEFT * 2)
        # 3. Key Vector (k^R)
        # Initially pointing RIGHT
        k_arrow = Arrow(start=ORIGIN, end=RIGHT * 2, color=YELLOW, buff=0, stroke_width=6)
        k_label = Text("kᴿ", font_size=32, color=YELLOW).next_to(k_arrow, UP, buff=0.1)
        k_group = VGroup(k_arrow, k_label).move_to(RIGHT * 2)
        # 4. RoPE Visualization Elements
        # A circular path to indicate rotation
        rotation_circle = Circle(radius=2.0, color=GREY, stroke_opacity=0.3).move_to(RIGHT * 2)
        # Axis lines for the complex plane visualization
        axis_h = Line(LEFT * 1, RIGHT * 5, color=GREY, stroke_opacity=0.3)
        axis_v = Line(DOWN * 2, UP * 2, color=GREY, stroke_opacity=0.3).move_to(RIGHT * 2)
        axes_group = VGroup(rotation_circle, axis_h, axis_v)
        # 5. Equation Text
        # k^R = RoPE(W_KR h_t)
        eq_part1 = Text("kᴿ = ", font_size=36, color=YELLOW)
        eq_part2 = Text("RoPE(", font_size=36, color=WHITE)
        eq_part3 = Text("W_KR", font_size=36, color=GREEN)
        eq_part4 = Text(" h_t", font_size=36, color=BLUE)
        eq_part5 = Text(")", font_size=36, color=WHITE)
        equation_group = VGroup(eq_part1, eq_part2, eq_part3, eq_part4, eq_part5).arrange(RIGHT, buff=0.1)
        equation_group.to_edge(DOWN, buff=0.5)
        # --- Animation Sequence ---
        # Animation 1: Introduce Input and Matrix (2.0s)
        self.play(
            FadeIn(input_group, shift=RIGHT),
            FadeIn(matrix_group, shift=UP),
            run_time=2.0
        )
        # Animation 2: Matrix Multiplication (2.0s)
        # Input moves into matrix, flashes, transforms into k vector
        self.play(
            input_group.animate.move_to(matrix_group.get_center()),
            run_time=1.0
        )
        self.play(
            FadeOut(input_group),
            matrix_rect.animate.set_fill(GREEN, opacity=0.8),
            run_time=0.5
        )
        # Matrix fades out as vector shoots out
        k_arrow.next_to(matrix_group, RIGHT, buff=0)
        k_label.next_to(k_arrow, UP, buff=0.1)
        self.play(
            ReplacementTransform(matrix_group, k_group),
            run_time=0.5
        )
        # Animation 3: RoPE Setup (1.5s)
        # Move vector to rotation center and show axes
        self.play(
            k_group.animate.move_to(RIGHT * 2),
            Create(axes_group),
            run_time=1.5
        )
        # Adjust label position relative to arrow for rotation
        k_label.add_updater(lambda m: m.next_to(k_arrow.get_end(), UP, buff=0.1))
        # Animation 4: The Rotation (RoPE) (3.5s)
        # Rotate the vector, change color to imply frequency/phase encoding
        # "Glowing with a frequency-based gradient"
        self.play(
            Rotate(k_arrow, angle=PI * 1.5, about_point=RIGHT * 2, rate_func=linear),
            k_arrow.animate.set_color(color=[TEAL, PURPLE]), # Gradient effect
            run_time=3.5
        )
        k_label.clear_updaters()
        # Animation 5: Equation and Conclusion (2.5s)
        self.play(
            Write(equation_group),
            k_arrow.animate.set_color(YELLOW), # Return to base color
            run_time=1.5
        )
        self.wait(1.064) # Fill remaining time to hit ~11.564s
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 11.564
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
