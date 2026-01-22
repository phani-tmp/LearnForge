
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
        # Scene 3: Implementing De-coupled Rotary Positional Embeddings (RoPE) - Part 2
        # Visualizing Low-Rank Joint Compression (MLA)
        # 1. Setup Massive KV Blocks (representing the memory bottleneck)
        kv_grid = VGroup()
        for i in range(4):
            for j in range(6):
                block = Rectangle(height=0.6, width=0.6, color=RED_E, fill_opacity=0.8)
                kv_grid.add(block)
        kv_grid.arrange_in_grid(rows=4, cols=6, buff=0.1)
        kv_label = Text("Massive KV Cache", font_size=36, color=RED).next_to(kv_grid, UP)
        kv_group = VGroup(kv_grid, kv_label)
        self.add(kv_group)
        self.wait(1)
        # Narration: "DeepSeek-V3 solves this with Multi-Head Latent Attention..."
        # Animation: Dissolve heavy blocks
        self.play(FadeOut(kv_group), run_time=2)
        # Narration: "...instead of caching full heads, we perform Low-Rank Joint Compression."
        # Setup: Input Vector h_t and Down-Projection Matrix W_DKV
        # Input Vector h_t (Blue column vector)
        h_t_rect = Rectangle(height=3, width=0.6, color=BLUE, fill_opacity=0.6)
        h_t_lines = VGroup(*[
            Line(start=LEFT*0.2, end=RIGHT*0.2, color=BLUE_E).move_to(h_t_rect.get_center() + UP*(y*0.5))
            for y in range(-2, 3)
        ])
        h_t_label = MarkupText("h<sub>t</sub>", font_size=32, color=BLUE).next_to(h_t_rect, DOWN)
        input_vector = VGroup(h_t_rect, h_t_lines, h_t_label).move_to(LEFT * 4)
        # Matrix W_DKV (Teal grid)
        w_rect = Rectangle(height=3.5, width=2.5, color=TEAL, fill_opacity=0.3)
        w_grid_lines = VGroup()
        # Vertical lines
        for i in range(1, 3):
            x_pos = -1.25 + i * (2.5/3)
            w_grid_lines.add(Line(start=UP*1.75 + RIGHT*x_pos, end=DOWN*1.75 + RIGHT*x_pos, color=TEAL_E))
        # Horizontal lines
        for i in range(1, 5):
            y_pos = 1.75 - i * (3.5/5)
            w_grid_lines.add(Line(start=LEFT*1.25 + UP*y_pos, end=RIGHT*1.25 + UP*y_pos, color=TEAL_E))
        w_matrix_group = VGroup(w_rect, w_grid_lines).move_to(ORIGIN)
        w_label = MarkupText("W<sub>DKV</sub>", font_size=32, color=TEAL).next_to(w_matrix_group, UP)
        matrix_full = VGroup(w_matrix_group, w_label)
        self.play(
            FadeIn(input_vector, shift=RIGHT),
            FadeIn(matrix_full, shift=DOWN),
            run_time=2
        )
        # Narration: "The input hidden state is squeezed through a down-projection matrix."
        # Animation: h_t enters the matrix
        self.play(
            input_vector.animate.move_to(w_matrix_group.get_center()),
            run_time=2
        )
        # Create the Latent Vector (Glowing Sphere)
        c_kv_circle = Circle(radius=0.35, color=YELLOW, fill_opacity=1)
        c_kv_glow = Circle(radius=0.6, color=YELLOW, fill_opacity=0.3, stroke_width=0)
        c_kv_label = MarkupText("c<sub>KV</sub>", font_size=32, color=YELLOW).next_to(c_kv_glow, DOWN)
        latent_vector = VGroup(c_kv_glow, c_kv_circle, c_kv_label).move_to(w_matrix_group.get_center())
        # Compression/Squeeze Animation
        # h_t disappears, flash, c_kv appears
        flash_rect = Rectangle(height=3.5, width=2.5, color=WHITE, fill_opacity=0.5).move_to(ORIGIN)
        self.play(
            FadeOut(input_vector, run_time=0.5),
            FadeIn(flash_rect, run_time=0.2),
            ReplacementTransform(flash_rect, latent_vector),
            run_time=1.5
        )
        # Move latent vector out to the right (Result)
        self.play(
            latent_vector.animate.move_to(RIGHT * 3.5),
            run_time=2
        )
        # Narration: Mathematical notation appears
        # Formula: c_KV = W_DKV * h_t
        equation = MarkupText("c<sub>KV</sub> = W<sub>DKV</sub> h<sub>t</sub>", font_size=48, color=WHITE)
        equation.to_edge(DOWN, buff=1)
        self.play(Write(equation), run_time=2)
        self.wait(1.8)
        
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
