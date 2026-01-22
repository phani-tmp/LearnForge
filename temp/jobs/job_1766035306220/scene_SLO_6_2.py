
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
        # Scene 6: Optimization: Absorbed Matrix Multiplications (Part 2)
        # 1. SETUP UI ELEMENTS (Memory Bar)
        # Memory bar placed in the top right corner
        mem_label = Text("Memory Usage", font_size=24).to_corner(UR).shift(LEFT * 0.5)
        mem_bg = Rectangle(width=0.5, height=3, stroke_color=WHITE, stroke_width=2).next_to(mem_label, DOWN)
        # Initial high memory usage (RED)
        mem_fill = Rectangle(width=0.5, height=2.8, color=RED, fill_opacity=0.8).move_to(mem_bg.get_bottom(), aligned_edge=DOWN)
        mem_group = VGroup(mem_label, mem_bg, mem_fill)
        # 2. SETUP INITIAL STATE (Bulky Matrices from previous context)
        # Representing the old Key and Value matrices that take up space
        bulky_k_rect = Rectangle(width=2, height=3, color=RED, fill_opacity=0.3).shift(LEFT * 2)
        bulky_k_grid = VGroup(*[
            Line(bulky_k_rect.get_corner(UL) + RIGHT * i * 0.5, bulky_k_rect.get_corner(DL) + RIGHT * i * 0.5)
            for i in range(1, 4)
        ] + [
            Line(bulky_k_rect.get_corner(UL) + DOWN * i * 0.5, bulky_k_rect.get_corner(UR) + DOWN * i * 0.5)
            for i in range(1, 6)
        ])
        bulky_k_label = Text("Keys (Full)", font_size=20).next_to(bulky_k_rect, UP)
        bulky_k = VGroup(bulky_k_rect, bulky_k_grid, bulky_k_label)
        bulky_v_rect = Rectangle(width=2, height=3, color=RED, fill_opacity=0.3).shift(RIGHT * 2)
        bulky_v_grid = VGroup(*[
            Line(bulky_v_rect.get_corner(UL) + RIGHT * i * 0.5, bulky_v_rect.get_corner(DL) + RIGHT * i * 0.5)
            for i in range(1, 4)
        ] + [
            Line(bulky_v_rect.get_corner(UL) + DOWN * i * 0.5, bulky_v_rect.get_corner(UR) + DOWN * i * 0.5)
            for i in range(1, 6)
        ])
        bulky_v_label = Text("Values (Full)", font_size=20).next_to(bulky_v_rect, UP)
        bulky_v = VGroup(bulky_v_rect, bulky_v_grid, bulky_v_label)
        full_bulky_group = VGroup(bulky_k, bulky_v)
        # Add initial elements
        self.add(mem_group, full_bulky_group)
        self.wait(1)
        # 3. TRANSITION: FADE OUT BULKY MATRICES
        # Narration: "DeepSeek-V3 solves this with Multi-head Latent Attention..."
        self.play(FadeOut(full_bulky_group), run_time=1.5)
        # 4. SETUP COMPRESSION PIPELINE
        # Input Vector h_t
        h_t_rect = Rectangle(width=0.5, height=3, color=BLUE, fill_opacity=0.5).shift(LEFT * 4)
        h_t_label = MarkupText("h<sub>t</sub>", font_size=24).next_to(h_t_rect, UP)
        h_t_group = VGroup(h_t_rect, h_t_label)
        # Down-projection Matrix W_DKV (The Funnel)
        # Visualized as a matrix inside a trapezoid to imply compression
        funnel_shape = Polygon(
            [-1.5, 2, 0], [1.5, 0.5, 0], [1.5, -0.5, 0], [-1.5, -2, 0],
            color=YELLOW, fill_opacity=0.1, stroke_width=2
        ).move_to(ORIGIN)
        w_dkv_matrix = Rectangle(width=2, height=2.5, color=YELLOW, fill_opacity=0.2).move_to(funnel_shape)
        w_dkv_grid = VGroup(*[
            Line(w_dkv_matrix.get_corner(UL) + RIGHT * i * 0.5, w_dkv_matrix.get_corner(DL) + RIGHT * i * 0.5, stroke_opacity=0.5)
            for i in range(1, 4)
        ] + [
            Line(w_dkv_matrix.get_corner(UL) + DOWN * i * 0.5, w_dkv_matrix.get_corner(UR) + DOWN * i * 0.5, stroke_opacity=0.5)
            for i in range(1, 5)
        ])
        w_dkv_label = MarkupText("W<sub>DKV</sub>", font_size=24, color=YELLOW).next_to(funnel_shape, UP)
        compression_unit = VGroup(funnel_shape, w_dkv_matrix, w_dkv_grid, w_dkv_label)
        # Latent Vector c_KV (The Output)
        # Much smaller/thinner
        c_kv_rect = Rectangle(width=0.3, height=1, color=TEAL, fill_opacity=0.8).shift(RIGHT * 4)
        # Add a glow effect (simple stroke)
        c_kv_glow = c_kv_rect.copy().set_stroke(TEAL, width=8, opacity=0.5).set_fill(opacity=0)
        c_kv_label = MarkupText("c<sub>KV</sub>", font_size=24, color=TEAL).next_to(c_kv_rect, UP)
        c_kv_subtext = Text("Latent Vector", font_size=16, color=TEAL).next_to(c_kv_rect, DOWN)
        c_kv_group = VGroup(c_kv_rect, c_kv_glow, c_kv_label, c_kv_subtext)
        # 5. ANIMATE COMPRESSION
        # Show input and matrix
        self.play(
            FadeIn(h_t_group, shift=RIGHT),
            FadeIn(compression_unit, shift=UP),
            run_time=2
        )
        # Animate h_t moving into the funnel
        # We create a copy that moves and shrinks
        processing_h = h_t_rect.copy()
        self.play(
            processing_h.animate.move_to(funnel_shape.get_center()).scale(0.5).set_opacity(0),
            run_time=1.5
        )
        # Flash/Pulse the matrix to indicate computation
        self.play(
            w_dkv_matrix.animate.set_fill(opacity=0.6),
            rate_func=there_and_back,
            run_time=0.5
        )
        # Animate c_KV emerging
        self.play(
            FadeIn(c_kv_group, shift=RIGHT),
            run_time=1.5
        )
        # 6. EXPLANATION TEXT
        explanation = Text("Low-Rank Joint Compression", font_size=32, color=WHITE).to_edge(DOWN, buff=1)
        self.play(Write(explanation), run_time=2)
        # 7. MEMORY OPTIMIZATION VISUALIZATION
        # Memory bar drops to green
        mem_fill_target = Rectangle(width=0.5, height=0.5, color=GREEN, fill_opacity=0.8).move_to(mem_bg.get_bottom(), aligned_edge=DOWN)
        self.play(
            Transform(mem_fill, mem_fill_target),
            c_kv_glow.animate.set_stroke(width=15, opacity=0.8).set_rate_func(there_and_back),
            run_time=3
        )
        # 8. HOLD AND FADE
        self.wait(2)
        self.play(
            FadeOut(h_t_group),
            FadeOut(compression_unit),
            FadeOut(c_kv_group),
            FadeOut(explanation),
            FadeOut(mem_group),
            run_time=2
        )
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 19.412
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
