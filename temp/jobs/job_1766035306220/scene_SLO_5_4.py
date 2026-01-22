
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
        # Scene 5: The Compressed Cache Strategy - Part 4
        # Focus: The parallel pathway generating the RoPE Key (k_R)
        # Duration: Approx 16.5 seconds
        # -----------------------------------------
        # 1. Define Visual Objects
        # -----------------------------------------
        # Input Vector h_t (Bottom)
        h_t_rect = Rectangle(width=3.0, height=0.6, color=BLUE, fill_opacity=0.3)
        h_t_char = Text("h", font_size=36, color=BLUE).move_to(h_t_rect.get_center() + LEFT * 0.1)
        h_t_sub = Text("t", font_size=24, color=BLUE).next_to(h_t_char, DR, buff=0.05).shift(UP*0.1)
        h_t_grp = VGroup(h_t_rect, h_t_char, h_t_sub).move_to(3.0 * DOWN)
        # Matrix W_KR (Lower Middle)
        w_kr_rect = Rectangle(width=2.5, height=1.5, color=TEAL, fill_opacity=0.3)
        # Create a grid look for the matrix
        grid_lines = VGroup()
        for i in range(1, 4):
            # Horizontal lines
            grid_lines.add(Line(
                start=w_kr_rect.get_left() + UP * (i*0.375 - 0.75), 
                end=w_kr_rect.get_right() + UP * (i*0.375 - 0.75), 
                stroke_width=1, color=TEAL_E
            ))
            # Vertical lines
            grid_lines.add(Line(
                start=w_kr_rect.get_bottom() + RIGHT * (i*0.625 - 1.25), 
                end=w_kr_rect.get_top() + RIGHT * (i*0.625 - 1.25), 
                stroke_width=1, color=TEAL_E
            ))
        w_kr_char = Text("W", font_size=36, color=WHITE).move_to(w_kr_rect.get_center() + LEFT * 0.2 + UP * 0.2)
        w_kr_sub = Text("KR", font_size=20, color=WHITE).next_to(w_kr_char, DR, buff=0.02)
        w_kr_grp = VGroup(w_kr_rect, grid_lines, w_kr_char, w_kr_sub).next_to(h_t_grp, UP, buff=1.2)
        # RoPE Block (Upper Middle)
        rope_frame = Square(side_length=1.5, color=GREEN, fill_opacity=0.2)
        rope_label = Text("RoPE", font_size=24, color=GREEN_A).move_to(rope_frame.get_top() + DOWN * 0.3)
        # Rotation Icon inside RoPE block
        arc_arrow = Arc(radius=0.4, start_angle=0, angle=PI*1.5, color=WHITE, stroke_width=3).add_tip()
        arc_arrow.move_to(rope_frame.get_center() + DOWN * 0.2)
        rope_grp = VGroup(rope_frame, rope_label, arc_arrow).next_to(w_kr_grp, UP, buff=1.2)
        # Output Vector k_R (Top) - Distinct thin vector
        k_r_rect = Rectangle(width=0.8, height=2.0, color=YELLOW, fill_opacity=0.4)
        k_r_char = Text("k", font_size=36, color=YELLOW).move_to(k_r_rect.get_center() + LEFT * 0.05)
        k_r_sub = Text("R", font_size=24, color=YELLOW).next_to(k_r_char, DR, buff=0.02).shift(UP*0.1)
        k_r_grp = VGroup(k_r_rect, k_r_char, k_r_sub).next_to(rope_grp, UP, buff=1.2)
        # Connecting Arrows
        arrow_1 = Arrow(start=h_t_grp.get_top(), end=w_kr_grp.get_bottom(), color=GREY, buff=0.1)
        arrow_2 = Arrow(start=w_kr_grp.get_top(), end=rope_grp.get_bottom(), color=GREY, buff=0.1)
        arrow_3 = Arrow(start=rope_grp.get_top(), end=k_r_grp.get_bottom(), color=GREY, buff=0.1)
        # Formula: k_R = RoPE(W_KR h_t)
        # Manually constructing for proper subscript alignment without LaTeX
        f_k = Text("k", font_size=42, color=YELLOW)
        f_k_sub = Text("R", font_size=24, color=YELLOW).next_to(f_k, DR, buff=0.02).shift(UP*0.05)
        f_eq = Text(" = ", font_size=42).next_to(f_k, RIGHT, buff=0.3)
        f_rope = Text("RoPE", font_size=42, color=GREEN).next_to(f_eq, RIGHT, buff=0.2)
        f_paren_l = Text("(", font_size=42).next_to(f_rope, RIGHT, buff=0.05)
        f_w = Text("W", font_size=42, color=TEAL).next_to(f_paren_l, RIGHT, buff=0.05)
        f_w_sub = Text("KR", font_size=24, color=TEAL).next_to(f_w, DR, buff=0.02).shift(UP*0.05)
        f_h = Text("h", font_size=42, color=BLUE).next_to(f_w, RIGHT, buff=0.4)
        f_h_sub = Text("t", font_size=24, color=BLUE).next_to(f_h, DR, buff=0.02).shift(UP*0.05)
        f_paren_r = Text(")", font_size=42).next_to(f_h, RIGHT, buff=0.3)
        formula_grp = VGroup(f_k, f_k_sub, f_eq, f_rope, f_paren_l, f_w, f_w_sub, f_h, f_h_sub, f_paren_r)
        formula_grp.to_edge(RIGHT, buff=1.0).shift(UP * 1.0)
        # -----------------------------------------
        # 2. Animation Sequence
        # -----------------------------------------
        # Narr: "However, positional information is sensitive..."
        self.play(FadeIn(h_t_grp, shift=UP), run_time=1.5)
        self.wait(0.5)
        # Narr: "...DeepSeek utilizes 'Decoupled Rotary Positional Embeddings.'"
        # Branching path animation
        self.play(
            GrowArrow(arrow_1),
            FadeIn(w_kr_grp, shift=UP),
            run_time=1.5
        )
        # Data flow packet
        packet = Circle(radius=0.1, color=WHITE, fill_opacity=1)
        packet.move_to(arrow_1.get_start())
        self.play(MoveAlongPath(packet, arrow_1), run_time=0.8)
        self.play(FadeOut(packet), run_time=0.1)
        # Narr: "A separate, parallel path generates..."
        self.play(
            GrowArrow(arrow_2),
            FadeIn(rope_grp, shift=UP),
            run_time=1.5
        )
        # RoPE Animation (Rotation)
        # Spin the arc inside the RoPE block to signify operation
        self.play(
            Rotate(arc_arrow, angle=-2*PI, about_point=rope_frame.get_center()),
            run_time=2.0,
            rate_func=smooth
        )
        # Narr: "...a dedicated 'RoPE Key' that carries positional data..."
        self.play(
            GrowArrow(arrow_3),
            FadeIn(k_r_grp, shift=UP),
            run_time=1.5
        )
        # Show Formula
        self.play(
            Write(formula_grp),
            run_time=2.0
        )
        # Hold for narration completion
        self.wait(5.0)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 16.532
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
