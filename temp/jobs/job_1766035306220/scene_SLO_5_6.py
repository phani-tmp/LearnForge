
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
        # Scene 5: The Compressed Cache Strategy: Storing Only Latents (c_KV) and RoPE Keys - Part 6
        # 1. Setup Objects
        # Compressed Latent Vector c_KV (Left)
        # Represented as a compact yellow rectangle
        c_kv_rect = Rectangle(height=1.5, width=0.6, fill_color=YELLOW, fill_opacity=1, stroke_color=WHITE)
        c_kv_text = Text("c_KV", font_size=20, color=BLACK).rotate(PI/2).move_to(c_kv_rect.get_center())
        c_kv_group = VGroup(c_kv_rect, c_kv_text).move_to(LEFT * 5)
        # Up-Projection Matrices (Center)
        # W_UK (Up-Projection Keys) - Blue
        w_uk_rect = Rectangle(height=2.2, width=2.2, fill_color=BLUE, fill_opacity=0.6, stroke_color=WHITE)
        w_uk_label = Text("W_UK", font_size=24, weight=BOLD).next_to(w_uk_rect, UP, buff=0.2)
        w_uk_group = VGroup(w_uk_rect, w_uk_label).move_to(UP * 2)
        # W_UV (Up-Projection Values) - Green
        w_uv_rect = Rectangle(height=2.2, width=2.2, fill_color=GREEN, fill_opacity=0.6, stroke_color=WHITE)
        w_uv_label = Text("W_UV", font_size=24, weight=BOLD).next_to(w_uv_rect, DOWN, buff=0.2)
        w_uv_group = VGroup(w_uv_rect, w_uv_label).move_to(DOWN * 2)
        # Ghostly/Reconstructed Vectors (Right)
        # Taller rectangles to represent expansion into higher dimensional head space
        # Keys k_C
        k_c_rect = Rectangle(height=3.5, width=0.6, fill_color=BLUE_E, fill_opacity=0.3, stroke_color=BLUE_B, stroke_opacity=0.8)
        k_c_lines = VGroup(*[
            Line(start=LEFT*0.25, end=RIGHT*0.25, stroke_width=1, color=BLUE_B).move_to(k_c_rect.get_center() + UP * (i - 2) * 0.7)
            for i in range(5)
        ])
        k_c_text = Text("k_C", font_size=20, color=BLUE_A).rotate(PI/2).move_to(k_c_rect.get_center())
        k_c_group = VGroup(k_c_rect, k_c_lines, k_c_text).move_to(RIGHT * 5 + UP * 2)
        # Values v_C
        v_c_rect = Rectangle(height=3.5, width=0.6, fill_color=GREEN_E, fill_opacity=0.3, stroke_color=GREEN_B, stroke_opacity=0.8)
        v_c_lines = VGroup(*[
            Line(start=LEFT*0.25, end=RIGHT*0.25, stroke_width=1, color=GREEN_B).move_to(v_c_rect.get_center() + UP * (i - 2) * 0.7)
            for i in range(5)
        ])
        v_c_text = Text("v_C", font_size=20, color=GREEN_A).rotate(PI/2).move_to(v_c_rect.get_center())
        v_c_group = VGroup(v_c_rect, v_c_lines, v_c_text).move_to(RIGHT * 5 + DOWN * 2)
        # Arrows
        arrow_c_uk = Arrow(c_kv_group.get_right(), w_uk_rect.get_left(), color=YELLOW_D, buff=0.2)
        arrow_c_uv = Arrow(c_kv_group.get_right(), w_uv_rect.get_left(), color=YELLOW_D, buff=0.2)
        arrow_uk_k = Arrow(w_uk_rect.get_right(), k_c_group.get_left(), color=BLUE_B, buff=0.2)
        arrow_uv_v = Arrow(w_uv_rect.get_right(), v_c_group.get_left(), color=GREEN_B, buff=0.2)
        # Formula Text
        formula = Text("k_C = W_UK × c_KV", font_size=32).to_edge(UP, buff=1)
        explanation = Text("Reconstructing Heads", font_size=24, color=GREY_B).next_to(formula, DOWN)
        # 2. Animations
        # Phase 1: Introduce Input (2s)
        self.play(FadeIn(c_kv_group, shift=RIGHT), run_time=1.5)
        self.wait(0.5)
        # Phase 2: Show Up-Projection Matrices (3s)
        self.play(
            FadeIn(w_uk_group, shift=DOWN),
            FadeIn(w_uv_group, shift=UP),
            run_time=2
        )
        self.wait(1)
        # Phase 3: Data Flow (Processing) (4s)
        # Animate copies of c_KV flowing into matrices
        c_copy_k = c_kv_rect.copy().set_opacity(0.5)
        c_copy_v = c_kv_rect.copy().set_opacity(0.5)
        self.play(
            Create(arrow_c_uk),
            Create(arrow_c_uv),
            run_time=1
        )
        self.play(
            MoveAlongPath(c_copy_k, Line(c_kv_group.get_center(), w_uk_rect.get_center())),
            MoveAlongPath(c_copy_v, Line(c_kv_group.get_center(), w_uv_rect.get_center())),
            run_time=1.5
        )
        self.remove(c_copy_k, c_copy_v)
        # Flash matrices to indicate computation
        self.play(
            w_uk_rect.animate.set_fill(opacity=0.9),
            w_uv_rect.animate.set_fill(opacity=0.9),
            run_time=0.5
        )
        self.play(
            w_uk_rect.animate.set_fill(opacity=0.6),
            w_uv_rect.animate.set_fill(opacity=0.6),
            run_time=1
        )
        # Phase 4: Output Reconstruction (4s)
        self.play(
            Create(arrow_uk_k),
            Create(arrow_uv_v),
            run_time=1.5
        )
        # "Ghostly" appearance
        self.play(
            FadeIn(k_c_group, scale=0.9),
            FadeIn(v_c_group, scale=0.9),
            run_time=2.5
        )
        # Phase 5: Formula and Conclusion (4s)
        self.play(
            Write(formula),
            FadeIn(explanation, shift=UP),
            run_time=2
        )
        self.wait(2)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 16.916
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
