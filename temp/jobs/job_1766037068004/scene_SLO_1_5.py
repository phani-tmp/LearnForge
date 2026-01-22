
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
        # Scene 1: Visualizing the Shift from Bulky KV Caches to Low-Rank Joint Compression (c_KV) - Part 5
        # Focus: Absorbed Matrix Multiplication (Merging W_UK and W_UQ)
        # 1. Setup Objects
        # Create the compressed latent vector (c_KV)
        c_kv_rect = Rectangle(height=3, width=0.5, color=TEAL, fill_opacity=0.5)
        c_kv_grid = VGroup(*[
            Line(c_kv_rect.get_corner(UL) + DOWN * i * 0.6, c_kv_rect.get_corner(UR) + DOWN * i * 0.6, color=TEAL)
            for i in range(1, 5)
        ])
        c_kv_label = Text("c_KV", font_size=24).next_to(c_kv_rect, DOWN)
        c_kv_group = VGroup(c_kv_rect, c_kv_grid, c_kv_label).move_to(RIGHT * 4)
        # Create the Up-projection Key Matrix (W_UK) - Initially expanding c_KV
        w_uk_rect = Square(side_length=2.0, color=BLUE, fill_opacity=0.5)
        w_uk_grid = VGroup(*[
            Line(w_uk_rect.get_corner(UL) + RIGHT * i * 0.5, w_uk_rect.get_corner(DL) + RIGHT * i * 0.5, color=BLUE_E)
            for i in range(1, 4)
        ])
        w_uk_grid.add(*[
            Line(w_uk_rect.get_corner(UL) + DOWN * i * 0.5, w_uk_rect.get_corner(UR) + DOWN * i * 0.5, color=BLUE_E)
            for i in range(1, 4)
        ])
        # Manually creating subscript label without Text
        w_uk_main = Text("W", font_size=36)
        w_uk_sub = Text("UK", font_size=20).next_to(w_uk_main, DR, buff=0.05).shift(UP * 0.1)
        w_uk_label = VGroup(w_uk_main, w_uk_sub).move_to(w_uk_rect.get_center())
        w_uk_group = VGroup(w_uk_rect, w_uk_grid, w_uk_label).next_to(c_kv_group, LEFT, buff=0.5)
        # Create the Query Projection Matrix (W_UQ) - Positioned to the left
        w_uq_rect = Square(side_length=2.0, color=RED, fill_opacity=0.5)
        w_uq_grid = VGroup(*[
            Line(w_uq_rect.get_corner(UL) + RIGHT * i * 0.5, w_uq_rect.get_corner(DL) + RIGHT * i * 0.5, color=RED_E)
            for i in range(1, 4)
        ])
        w_uq_grid.add(*[
            Line(w_uq_rect.get_corner(UL) + DOWN * i * 0.5, w_uq_rect.get_corner(UR) + DOWN * i * 0.5, color=RED_E)
            for i in range(1, 4)
        ])
        # Manually creating subscript label
        w_uq_main = Text("W", font_size=36)
        w_uq_sub = Text("UQ", font_size=20).next_to(w_uq_main, DR, buff=0.05).shift(UP * 0.1)
        w_uq_label = VGroup(w_uq_main, w_uq_sub).move_to(w_uq_rect.get_center())
        w_uq_group = VGroup(w_uq_rect, w_uq_grid, w_uq_label).move_to(LEFT * 4)
        # Create the Fused Matrix (Result of absorption)
        w_fused_rect = Square(side_length=2.0, color=PURPLE, fill_opacity=0.6)
        w_fused_lines = VGroup(
            Line(w_fused_rect.get_corner(UL), w_fused_rect.get_corner(DR), color=WHITE),
            Line(w_fused_rect.get_corner(UR), w_fused_rect.get_corner(DL), color=WHITE)
        )
        w_fused_text = Text("Absorbed", font_size=24).move_to(w_fused_rect.get_center() + UP * 0.3)
        w_fused_text2 = Text("Matrix", font_size=24).next_to(w_fused_text, DOWN, buff=0.1)
        w_fused_group = VGroup(w_fused_rect, w_fused_lines, w_fused_text, w_fused_text2).move_to(w_uq_group.get_center())
        # Operation Symbols
        times_sym = Text("×", font_size=40).move_to((w_uq_group.get_center() + w_uk_group.get_center()) / 2)
        # 2. Animation Sequence
        # Initial State: Show components
        self.play(
            FadeIn(c_kv_group),
            FadeIn(w_uk_group),
            FadeIn(w_uq_group),
            run_time=2
        )
        # Narration: "...perform 'Absorbed Matrix Multiplication'..."
        # Visual: Highlight the gap and the potential bulky operation
        ghost_expansion = Rectangle(height=3, width=2, color=GREY, fill_opacity=0.2).next_to(w_uk_group, RIGHT)
        self.play(FadeIn(ghost_expansion), run_time=1)
        self.play(FadeOut(ghost_expansion), run_time=1)
        # Narration: "...merged directly into the attention calculation..."
        # Visual: Slide W_UK to the left to meet W_UQ
        self.play(
            w_uk_group.animate.move_to(w_uq_group.get_center()),
            run_time=3
        )
        # Visual: Flash/Transform into the fused matrix
        self.play(
            ReplacementTransform(VGroup(w_uq_group, w_uk_group), w_fused_group),
            run_time=2
        )
        # Narration: "...skipping unnecessary steps."
        # Visual: Show direct interaction (lines) between Fused Matrix and c_KV
        # This represents the score calculation happening directly on the compressed vector
        connection_lines = VGroup()
        for i in range(4):
            start = w_fused_group.get_right() + UP * (1 - i*0.6)
            end = c_kv_group.get_left() + UP * (1 - i*0.6)
            line = Line(start, end, color=YELLOW)
            connection_lines.add(line)
        score_text = Text("Score", font_size=30, color=YELLOW).next_to(connection_lines, UP)
        self.play(
            Create(connection_lines),
            Write(score_text),
            run_time=3
        )
        # Pulse to emphasize efficiency
        self.play(
            w_fused_group.animate.scale(1.1).set_color(YELLOW),
            c_kv_group.animate.set_color(YELLOW),
            run_time=1
        )
        self.play(
            w_fused_group.animate.scale(1/1.1).set_color(PURPLE),
            c_kv_group.animate.set_color(TEAL),
            run_time=1
        )
        # Final hold to fill time
        self.wait(2.412)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 16.412
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
