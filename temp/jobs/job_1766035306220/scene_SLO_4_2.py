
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
        # Scene 4: Defining the Up-Projection Matrices (W_UK and W_UV) - Part 2
        # (Note: Based on Visual Plan, this scene actually visualizes the Down-Projection/Compression step)
        # 1. Setup Title and Architecture Context
        title = Text("Multi-head Latent Attention (MLA)", font_size=36, color=BLUE)
        title.to_edge(UP)
        # 2. Define Visual Elements
        # Input Vector h_t (Tall, high-dimensional)
        input_height = 4
        input_width = 0.5
        input_rect = Rectangle(height=input_height, width=input_width, color=WHITE, fill_opacity=0.2)
        input_rect.set_stroke(WHITE, width=2)
        # Add a "glow" effect
        input_glow = input_rect.copy().set_stroke(WHITE, width=8, opacity=0.3).set_fill(opacity=0)
        input_group = VGroup(input_rect, input_glow).shift(LEFT * 4)
        # Label for h_t
        label_h = Text("h", font_size=32, color=WHITE)
        label_h_sub = Text("t", font_size=20, color=WHITE).next_to(label_h, DR, buff=0.05)
        label_h_group = VGroup(label_h, label_h_sub).next_to(input_group, UP)
        # Down-Projection Matrix W_DKV
        matrix_width = 3
        matrix_height = 2.5
        matrix_rect = Rectangle(height=matrix_height, width=matrix_width, color=GREEN, fill_opacity=0.3)
        grid_lines = VGroup()
        for i in range(1, 5):
            line = Line(
                start=matrix_rect.get_corner(UL) + RIGHT * (i * matrix_width / 5),
                end=matrix_rect.get_corner(DL) + RIGHT * (i * matrix_width / 5),
                color=GREEN_E
            )
            grid_lines.add(line)
        for i in range(1, 4):
            line = Line(
                start=matrix_rect.get_corner(UL) + DOWN * (i * matrix_height / 4),
                end=matrix_rect.get_corner(UR) + DOWN * (i * matrix_height / 4),
                color=GREEN_E
            )
            grid_lines.add(line)
        matrix_group = VGroup(matrix_rect, grid_lines).move_to(ORIGIN)
        # Label for Matrix
        label_W = Text("W", font_size=32, color=GREEN)
        label_W_sub = Text("DKV", font_size=20, color=GREEN).next_to(label_W, DR, buff=0.05)
        label_W_group = VGroup(label_W, label_W_sub).next_to(matrix_group, UP)
        # Compressed Latent Vector c_KV (Small, dense node)
        comp_radius = 0.4
        comp_circle = Circle(radius=comp_radius, color=YELLOW, fill_opacity=0.8)
        comp_glow = Circle(radius=comp_radius + 0.1, color=YELLOW, stroke_width=10, stroke_opacity=0.3)
        comp_group = VGroup(comp_circle, comp_glow).shift(RIGHT * 4)
        # Label for c_KV
        label_c = Text("c", font_size=32, color=YELLOW)
        label_c_sub = Text("KV", font_size=20, color=YELLOW).next_to(label_c, DR, buff=0.05)
        label_c_group = VGroup(label_c, label_c_sub).next_to(comp_group, UP)
        # 3. Connection Arrows
        arrow_in = Arrow(start=input_group.get_right(), end=matrix_group.get_left(), color=GREY)
        arrow_out = Arrow(start=matrix_group.get_right(), end=comp_group.get_left(), color=GREY)
        # 4. Equation Construction (Unicode Text)
        # Equation: c_KV = W_DKV * h_t
        eq_c = Text("c", font_size=40, color=YELLOW)
        eq_c_sub = Text("KV", font_size=24, color=YELLOW).next_to(eq_c, DR, buff=0.05)
        eq_eq = Text("=", font_size=40).next_to(eq_c_sub, RIGHT, buff=0.2)
        # Re-align equal sign vertically
        eq_eq.align_to(eq_c, DOWN).shift(UP * 0.1)
        eq_W = Text("W", font_size=40, color=GREEN).next_to(eq_eq, RIGHT, buff=0.2)
        eq_W_sub = Text("DKV", font_size=24, color=GREEN).next_to(eq_W, DR, buff=0.05)
        eq_h = Text("h", font_size=40, color=WHITE).next_to(eq_W_sub, RIGHT, buff=0.2)
        # Align h with W
        eq_h.align_to(eq_W, DOWN)
        eq_h_sub = Text("t", font_size=24, color=WHITE).next_to(eq_h, DR, buff=0.05)
        equation_group = VGroup(eq_c, eq_c_sub, eq_eq, eq_W, eq_W_sub, eq_h, eq_h_sub)
        equation_group.move_to(DOWN * 2.5)
        # 5. Animation Sequence
        # Step 1: Intro
        self.play(Write(title), run_time=1.5)
        # Step 2: Show Input
        self.play(
            FadeIn(input_group, shift=UP),
            Write(label_h_group),
            run_time=2
        )
        # Step 3: Show Matrix and Arrow
        self.play(
            Create(arrow_in),
            FadeIn(matrix_group, scale=0.8),
            Write(label_W_group),
            run_time=2
        )
        # Step 4: Compression Animation
        # Animate a copy of the input merging into the matrix, then a beam to the output
        flow_rect = input_rect.copy().set_fill(BLUE, 0.5).set_stroke(width=0)
        self.play(
            flow_rect.animate.move_to(matrix_group.get_center()).scale(0.1).set_opacity(0),
            matrix_rect.animate.set_fill(GREEN, 0.6),
            run_time=1.5
        )
        self.play(matrix_rect.animate.set_fill(GREEN, 0.3), run_time=0.5)
        # Produce output
        beam = Line(matrix_group.get_right(), comp_group.get_left(), color=YELLOW, stroke_width=5)
        self.play(
            Create(beam),
            run_time=0.5
        )
        self.play(
            ReplacementTransform(beam, arrow_out),
            FadeIn(comp_group, scale=0.5),
            Write(label_c_group),
            run_time=1.5
        )
        # Step 5: Pulse the compressed node to emphasize "High Compression"
        self.play(
            comp_group.animate.scale(1.2),
            run_time=0.5
        )
        self.play(
            comp_group.animate.scale(1/1.2),
            run_time=0.5
        )
        # Step 6: Show Equation
        self.play(
            Write(equation_group),
            run_time=2
        )
        # Step 7: Text description of Low-Rank Compression
        desc_text = Text("Low-Rank Joint Compression", font_size=28, color=GREY_A)
        desc_text.next_to(equation_group, DOWN, buff=0.5)
        self.play(FadeIn(desc_text), run_time=1.5)
        # Hold for narration
        self.wait(2)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 18.644
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
