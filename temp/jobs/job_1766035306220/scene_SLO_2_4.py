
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
        # Scene 2: DeepSeek-V3 MLA: Low-Rank Joint Compression (c_KV) Mechanism - Part 4
        # Focus: The decoupled RoPE key path (W_KR)
        # Create input hidden state h_t
        h_t_box = Rectangle(width=4.0, height=0.6, color=BLUE, fill_opacity=0.3).to_edge(DOWN, buff=1.0)
        h_t_text = Text("h_t (Hidden State)", font_size=24, color=BLUE_A).move_to(h_t_box)
        h_t_group = VGroup(h_t_box, h_t_text)
        # Create the Matrix W_KR
        w_kr_box = Rectangle(width=2.5, height=1.5, color=GREEN, fill_opacity=0.3)
        # Position it to the right and up, implying a branch separate from the main compression
        w_kr_box.move_to(RIGHT * 3 + UP * 0.5)
        # Grid lines for matrix effect
        grid_lines = VGroup()
        for i in range(1, 4):
            v_line = Line(w_kr_box.get_top() + RIGHT * (i * 0.5 - 1.0), w_kr_box.get_bottom() + RIGHT * (i * 0.5 - 1.0), color=GREEN_E)
            grid_lines.add(v_line)
        for i in range(1, 3):
            h_line = Line(w_kr_box.get_left() + UP * (i * 0.5 - 0.75), w_kr_box.get_right() + UP * (i * 0.5 - 0.75), color=GREEN_E)
            grid_lines.add(h_line)
        w_kr_label = Text("W_KR", font_size=24, color=GREEN_A).next_to(w_kr_box, RIGHT)
        w_kr_group = VGroup(w_kr_box, grid_lines, w_kr_label)
        # Create RoPE Block
        rope_circle = Circle(radius=0.7, color=YELLOW, fill_opacity=0.2).next_to(w_kr_box, UP, buff=1.5)
        rope_text = Text("RoPE", font_size=20, color=YELLOW).move_to(rope_circle)
        # Add a rotation indicator
        rope_arc = Arc(radius=0.5, start_angle=0, angle=PI*1.5, color=YELLOW_D).move_to(rope_circle)
        rope_arrow_tip = Arrow(rope_arc.get_end(), rope_arc.get_end() + UP*0.01, color=YELLOW_D, buff=0).scale(0.5)
        rope_icon = VGroup(rope_circle, rope_text, rope_arc, rope_arrow_tip)
        # Create Output k^R
        k_r_vec = Rectangle(width=0.4, height=2.0, color=RED, fill_opacity=0.4).next_to(rope_circle, UP, buff=1.0)
        # Manually constructing k^R label
        k_char = Text("k", font_size=30, color=RED)
        r_char = Text("R", font_size=18, color=RED).next_to(k_char, UR, buff=0.05)
        k_r_label = VGroup(k_char, r_char).next_to(k_r_vec, RIGHT)
        k_r_group = VGroup(k_r_vec, k_r_label)
        # Connection Lines
        # Path 1: h_t to W_KR (Curved)
        path_to_matrix = Line(h_t_box.get_top(), w_kr_box.get_bottom(), color=WHITE)
        # Path 2: W_KR to RoPE
        path_to_rope = Line(w_kr_box.get_top(), rope_circle.get_bottom(), color=WHITE)
        # Path 3: RoPE to k^R
        path_to_out = Line(rope_circle.get_top(), k_r_vec.get_bottom(), color=WHITE)
        # Ghost Path (Left side - Compression path for context)
        ghost_path = Line(h_t_box.get_top(), UL * 3, color=GREY, stroke_opacity=0.3)
        ghost_label = Text("Compression Path", font_size=18, color=GREY).next_to(ghost_path.get_end(), UP)
        # Equation Construction: k^R = RoPE(W_KR h_t)
        eq_k = Text("k", font_size=40, color=RED)
        eq_R = Text("R", font_size=24, color=RED).next_to(eq_k, UR, buff=0.05)
        eq_eq = Text(" = ", font_size=40).next_to(eq_k, RIGHT, buff=0.3)
        eq_rope = Text("RoPE", font_size=36, color=YELLOW).next_to(eq_eq, RIGHT)
        eq_lp = Text("(", font_size=36).next_to(eq_rope, RIGHT, buff=0.05)
        eq_w = Text("W", font_size=36, color=GREEN)
        eq_kr_sub = Text("KR", font_size=24, color=GREEN).next_to(eq_w, DR, buff=0.02)
        eq_w_grp = VGroup(eq_w, eq_kr_sub).next_to(eq_lp, RIGHT, buff=0.1)
        eq_h = Text("h", font_size=36, color=BLUE)
        eq_t_sub = Text("t", font_size=24, color=BLUE).next_to(eq_h, DR, buff=0.02)
        eq_h_grp = VGroup(eq_h, eq_t_sub).next_to(eq_w_grp, RIGHT, buff=0.15)
        eq_rp = Text(")", font_size=36).next_to(eq_h_grp, RIGHT, buff=0.05)
        equation_group = VGroup(eq_k, eq_R, eq_eq, eq_rope, eq_lp, eq_w_grp, eq_h_grp, eq_rp)
        equation_group.to_corner(UL).shift(DOWN * 0.5 + RIGHT * 0.5)
        # ANIMATION SEQUENCE
        # 1. Setup (2s)
        self.play(FadeIn(h_t_group), Create(ghost_path), FadeIn(ghost_label))
        self.wait(1)
        # 2. Branching to W_KR (3s)
        self.play(Create(path_to_matrix), run_time=1.5)
        self.play(
            FadeIn(w_kr_group, shift=UP),
            run_time=1.5
        )
        # 3. Data flow through Matrix (3s)
        dot_matrix = Dot(color=BLUE).move_to(path_to_matrix.get_start())
        self.play(MoveAlongPath(dot_matrix, path_to_matrix), run_time=1.0)
        self.play(
            Flash(w_kr_box, color=GREEN, flash_radius=1.5),
            dot_matrix.animate.move_to(w_kr_box.get_center()).set_color(GREEN),
            run_time=0.5
        )
        self.play(
            dot_matrix.animate.move_to(path_to_rope.get_end()),
            Create(path_to_rope),
            run_time=1.5
        )
        self.remove(dot_matrix)
        # 4. RoPE Operation (4s)
        self.play(FadeIn(rope_icon, scale=0.5))
        self.play(Rotate(rope_arc, angle=PI*2, about_point=rope_circle.get_center()), run_time=2.0)
        self.wait(1)
        # 5. Output Generation (3s)
        self.play(Create(path_to_out))
        self.play(
            Transform(rope_circle.copy(), k_r_vec, replace_mobject_with_target_in_scene=True),
            FadeIn(k_r_label, shift=RIGHT),
            run_time=2.0
        )
        # 6. Equation and Hold (3.9s)
        self.play(Write(equation_group), run_time=2.0)
        self.wait(1.932)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 18.932
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
