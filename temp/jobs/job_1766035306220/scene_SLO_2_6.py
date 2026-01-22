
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
        # Scene 2: DeepSeek-V3 MLA: Low-Rank Joint Compression (c_KV) Mechanism - Part 6
        # 1. Setup Objects
        # ----------------
        # Create c_KV (Latent Vector) - Left Side
        c_text = Text("c", font_size=36, color=BLUE)
        kv_text = Text("KV", font_size=20, color=BLUE).next_to(c_text, DR, buff=0.05).shift(UP*0.1)
        c_kv_label = VGroup(c_text, kv_text)
        c_kv_rect = Rectangle(height=2.0, width=0.6, color=BLUE, fill_opacity=0.5)
        c_kv_lines = VGroup(*[
            Line(start=c_kv_rect.get_left() + UP*i, end=c_kv_rect.get_right() + UP*i, color=BLUE_E)
            for i in [-0.8, -0.4, 0, 0.4, 0.8]
        ])
        c_kv_group = VGroup(c_kv_rect, c_kv_lines, c_kv_label.next_to(c_kv_rect, UP))
        c_kv_group.to_edge(LEFT, buff=1.0)
        # Create Ghost Matrices (W_UK and W_UV) - Middle
        # Upper Matrix (Keys)
        w_uk_rect = Rectangle(height=2.5, width=1.8, color=GREY, fill_opacity=0.2)
        w_text_u = Text("W", font_size=36, color=GREY_A)
        uk_text = Text("UK", font_size=20, color=GREY_A).next_to(w_text_u, DR, buff=0.05).shift(UP*0.1)
        w_uk_label = VGroup(w_text_u, uk_text).move_to(w_uk_rect)
        w_uk_group = VGroup(w_uk_rect, w_uk_label).shift(UP * 2 + LEFT * 0.5)
        # Lower Matrix (Values)
        w_uv_rect = Rectangle(height=2.5, width=1.8, color=GREY, fill_opacity=0.2)
        w_text_l = Text("W", font_size=36, color=GREY_A)
        uv_text = Text("UV", font_size=20, color=GREY_A).next_to(w_text_l, DR, buff=0.05).shift(UP*0.1)
        w_uv_label = VGroup(w_text_l, uv_text).move_to(w_uv_rect)
        w_uv_group = VGroup(w_uv_rect, w_uv_label).shift(DOWN * 2 + LEFT * 0.5)
        # Create Output Tensors (k^C and v^C) - Right Side
        # Key Tensor (Top Right)
        k_rect = Rectangle(height=3.0, width=1.0, color=YELLOW, fill_opacity=0.3)
        k_text = Text("k", font_size=36, color=YELLOW)
        c_super = Text("C", font_size=20, color=YELLOW).next_to(k_text, UR, buff=0.05).shift(DOWN*0.1)
        k_label = VGroup(k_text, c_super).next_to(k_rect, UP)
        # Add grid lines to imply multi-head structure
        k_grid = VGroup(*[
            Line(k_rect.get_left() + UP*i, k_rect.get_right() + UP*i, color=YELLOW_E, stroke_opacity=0.5) 
            for i in [-1.2, -0.6, 0, 0.6, 1.2]
        ])
        k_group = VGroup(k_rect, k_grid, k_label).move_to(RIGHT * 4.5 + UP * 2)
        # Value Tensor (Bottom Right)
        v_rect = Rectangle(height=3.0, width=1.0, color=RED, fill_opacity=0.3)
        v_text = Text("v", font_size=36, color=RED)
        c_super_v = Text("C", font_size=20, color=RED).next_to(v_text, UR, buff=0.05).shift(DOWN*0.1)
        v_label = VGroup(v_text, c_super_v).next_to(v_rect, UP)
        # Add grid lines
        v_grid = VGroup(*[
            Line(v_rect.get_left() + UP*i, v_rect.get_right() + UP*i, color=RED_E, stroke_opacity=0.5) 
            for i in [-1.2, -0.6, 0, 0.6, 1.2]
        ])
        v_group = VGroup(v_rect, v_grid, v_label).move_to(RIGHT * 4.5 + DOWN * 2)
        # Create Projection Lines (Dotted)
        # Path 1: c_KV -> W_UK -> k^C
        line_c_wuk = DashedLine(start=c_kv_rect.get_right(), end=w_uk_rect.get_left(), color=GREY)
        line_wuk_k = DashedLine(start=w_uk_rect.get_right(), end=k_rect.get_left(), color=YELLOW)
        # Path 2: c_KV -> W_UV -> v^C
        line_c_wuv = DashedLine(start=c_kv_rect.get_right(), end=w_uv_rect.get_left(), color=GREY)
        line_wuv_v = DashedLine(start=w_uv_rect.get_right(), end=v_rect.get_left(), color=RED)
        # 2. Animation Sequence
        # ---------------------
        # Initial State
        self.play(FadeIn(c_kv_group), run_time=1.5)
        self.wait(1)
        # Narration: "...latent vector c_KV can be up-projected..."
        # Show the Ghost Matrices appearing
        self.play(
            FadeIn(w_uk_group, shift=DOWN * 0.5),
            FadeIn(w_uv_group, shift=UP * 0.5),
            run_time=2.0
        )
        self.wait(1)
        # Narration: "...using matrices W_UK and W_UV."
        # Animate the projection lines extending
        self.play(
            Create(line_c_wuk),
            Create(line_c_wuv),
            run_time=1.5
        )
        self.wait(0.5)
        # Pass through the matrices
        self.play(
            Create(line_wuk_k),
            Create(line_wuv_v),
            run_time=1.5
        )
        # Narration: "...expands the compressed data back into the multi-head Key and Value..."
        # Form the ghostly output tensors
        self.play(
            FadeIn(k_group, scale=0.8),
            FadeIn(v_group, scale=0.8),
            run_time=2.5
        )
        # Add explanatory text
        explanation_text = Text(
            "Up-Projection: Latent Space → Multi-Head Space",
            font_size=24,
            color=WHITE
        ).to_edge(DOWN, buff=0.5)
        self.play(Write(explanation_text), run_time=2.0)
        # Subtle pulse to emphasize the "Ghost/Mathematical" nature
        self.play(
            w_uk_rect.animate.set_fill(opacity=0.3),
            w_uv_rect.animate.set_fill(opacity=0.3),
            k_rect.animate.set_fill(opacity=0.4),
            v_rect.animate.set_fill(opacity=0.4),
            run_time=1.5
        )
        self.play(
            w_uk_rect.animate.set_fill(opacity=0.2),
            w_uv_rect.animate.set_fill(opacity=0.2),
            k_rect.animate.set_fill(opacity=0.3),
            v_rect.animate.set_fill(opacity=0.3),
            run_time=1.5
        )
        # Final hold for narration completion
        self.wait(5.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 22.628
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
