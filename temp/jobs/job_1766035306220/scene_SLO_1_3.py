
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
        # Scene 1: Visualizing the Standard Transformer Attention Block and KV Cache Constraints - Part 3
        # Focus: RoPE Key generation (k_R) from input (h_t) via W_KR
        # Duration: ~14.42 seconds
        # Setup visual elements
        # 1. Input vector h_t (Blue)
        # 2. Matrix W_KR (Green)
        # 3. RoPE operation (Rotation animation)
        # 4. Output vector k_R (Yellow)
        # 5. Equation (Text/MarkupText)
        # Define objects
        # Input representation
        input_col = VGroup()
        input_rect = Rectangle(height=2.5, width=0.5, fill_color=BLUE, fill_opacity=0.5, color=BLUE)
        input_grid = VGroup(*[Line(start=input_rect.get_corner(UL) + DOWN*i*0.5, end=input_rect.get_corner(UR) + DOWN*i*0.5, color=BLUE_E) for i in range(1, 5)])
        input_label = MarkupText("h<sub>t</sub>", font_size=32).next_to(input_rect, DOWN)
        input_col.add(input_rect, input_grid, input_label)
        input_col.to_edge(LEFT, buff=1.5)
        # The Matrix W_KR
        matrix_group = VGroup()
        matrix_rect = Square(side_length=1.5, fill_color=GREEN, fill_opacity=0.2, color=GREEN)
        matrix_lines_h = VGroup(*[Line(start=matrix_rect.get_corner(UL) + DOWN*i*0.375, end=matrix_rect.get_corner(UR) + DOWN*i*0.375, stroke_width=1, color=GREEN_E) for i in range(1, 4)])
        matrix_lines_v = VGroup(*[Line(start=matrix_rect.get_corner(UL) + RIGHT*i*0.375, end=matrix_rect.get_corner(DL) + RIGHT*i*0.375, stroke_width=1, color=GREEN_E) for i in range(1, 4)])
        matrix_label = MarkupText("W<sub>KR</sub>", font_size=28).next_to(matrix_rect, UP)
        matrix_group.add(matrix_rect, matrix_lines_h, matrix_lines_v, matrix_label)
        matrix_group.move_to(LEFT * 0.5) # Center-leftish
        # Connection Arrow 1 (Input to Matrix)
        arrow_1 = Arrow(start=input_rect.get_right(), end=matrix_rect.get_left(), color=WHITE, buff=0.2)
        # RoPE Section
        rope_center = RIGHT * 3.5
        rope_circle = Circle(radius=0.8, color=GREY, stroke_opacity=0.5, stroke_width=2).move_to(rope_center)
        rope_label = Text("RoPE", font_size=24, color=GREY_A).next_to(rope_circle, UP)
        # Connection Arrow 2 (Matrix to RoPE area)
        arrow_2 = Arrow(start=matrix_rect.get_right(), end=rope_circle.get_left(), color=WHITE, buff=0.2)
        # The Vectors
        # Intermediate vector (pre-rotation)
        vec_pre = Arrow(start=ORIGIN, end=UP*1.2, color=YELLOW_B, stroke_width=4).move_to(rope_center).shift(DOWN*0.6)
        # Post-rotation vector (k_R)
        vec_post = Arrow(start=ORIGIN, end=UR*1.2, color=YELLOW, stroke_width=4).move_to(rope_center).shift(DOWN*0.4 + LEFT*0.2)
        # Rotation indicator
        rot_arc = Arc(radius=0.5, start_angle=PI/2, angle=-PI/4, arc_center=rope_center, color=WHITE)
        rot_arrow = Arrow(start=ORIGIN, end=RIGHT, stroke_width=0, tip_length=0.15, color=WHITE).next_to(rot_arc.get_end(), DR, buff=0)
        # Final Label k_R
        k_r_label = MarkupText("k<sub>R</sub>", font_size=32, color=YELLOW).next_to(rope_circle, RIGHT)
        # Equation
        equation = MarkupText(
            "k<sub>R</sub><sup>t</sup> = RoPE( W<sub>KR</sub> h<sub>t</sub> )",
            font_size=42
        ).to_edge(DOWN, buff=1.0)
        # ANIMATION SEQUENCE
        # 1. Intro Input (2s)
        self.play(FadeIn(input_col, shift=RIGHT), run_time=1.5)
        self.wait(0.5)
        # 2. Branching to Matrix (3s)
        # Show the path splitting/moving to the matrix
        self.play(
            Create(arrow_1),
            FadeIn(matrix_group, shift=UP),
            run_time=1.5
        )
        # Visualize data flowing through
        dot_flow = Dot(color=YELLOW).move_to(arrow_1.get_start())
        self.play(MoveAlongPath(dot_flow, Line(arrow_1.get_start(), arrow_1.get_end())), run_time=1.0)
        self.play(FadeOut(dot_flow), run_time=0.5)
        # 3. Matrix Transformation & Move to RoPE (3s)
        self.play(
            Create(arrow_2),
            Create(rope_circle),
            Write(rope_label),
            run_time=1.5
        )
        # Show vector appearing in the RoPE circle
        self.play(GrowArrow(vec_pre), run_time=1.0)
        self.wait(0.5)
        # 4. RoPE Animation (Rotation) (3s)
        # Rotate the vector
        self.play(
            Transform(vec_pre, vec_post),
            Create(rot_arc),
            run_time=1.5
        )
        self.play(
            Write(k_r_label),
            vec_pre.animate.set_color(YELLOW), # Ensure it's fully yellow
            run_time=1.0
        )
        self.wait(0.5)
        # 5. Equation and Conclusion (3.42s)
        self.play(Write(equation), run_time=1.5)
        # Emphasize the "k_R" part of the equation and the vector
        box_eq = SurroundingRectangle(equation[0:3], color=YELLOW, buff=0.1)
        self.play(
            Create(box_eq),
            Indicate(vec_pre, color=YELLOW),
            run_time=1.0
        )
        self.wait(0.92) # Padding to reach ~14.42s
        # Cleanup (Optional, but good practice if part of larger sequence)
        self.play(FadeOut(box_eq), run_time=0.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 14.42
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
