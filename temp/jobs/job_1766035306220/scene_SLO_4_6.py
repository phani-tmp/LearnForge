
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
        # Scene 4: Defining the Up-Projection Matrices (W_UK and W_UV) - Part 6
        # Focus: KV Cache Compression logic
        # 1. Setup Objects
        # ---------------------------------------------------------
        # Define the Cache Region (Right side)
        cache_frame = Rectangle(width=4, height=5, color=GREY).to_edge(RIGHT, buff=1.0)
        cache_label = Text("KV Cache", font_size=24, color=GREY).next_to(cache_frame, UP)
        # Define the "Expanded" Matrices (The heavy items we don't want to cache)
        # Represented as large grids
        def create_matrix_grid(label_text, color):
            grid = VGroup(*[Square(side_length=0.4) for _ in range(16)])
            grid.arrange_in_grid(rows=4, cols=4, buff=0)
            grid.set_stroke(color, 1)
            grid.set_fill(color, 0.2)
            lbl = Text(label_text, font_size=24, color=WHITE).next_to(grid, UP, buff=0.1)
            return VGroup(grid, lbl)
        w_uk_group = create_matrix_grid("W_UK", BLUE)
        w_uv_group = create_matrix_grid("W_UV", TEAL)
        # Group the heavy matrices
        heavy_matrices = VGroup(w_uk_group, w_uv_group).arrange(DOWN, buff=0.5)
        heavy_matrices.to_edge(LEFT, buff=1.0)
        # Define the "Compressed" Latents (The light items we DO cache)
        # c_KV (Latent vector) - Represented as a compact vertical bar (vector)
        c_kv_rect = Rectangle(width=0.4, height=2.0, color=GREEN, fill_opacity=0.8)
        c_kv_label = Text("c_KV", font_size=20).next_to(c_kv_rect, DOWN)
        c_kv_group = VGroup(c_kv_rect, c_kv_label)
        # k_R (RoPE Key) - Represented as a thin arrow/vector
        k_r_arrow = Arrow(start=ORIGIN, end=UP*1.5, color=YELLOW, buff=0)
        k_r_label = Text("k_R", font_size=20).next_to(k_r_arrow, DOWN)
        k_r_group = VGroup(k_r_arrow, k_r_label)
        # Group the light items
        light_latents = VGroup(c_kv_group, k_r_group).arrange(RIGHT, buff=0.5)
        light_latents.next_to(heavy_matrices, RIGHT, buff=1.0)
        # 2. Animation Sequence
        # ---------------------------------------------------------
        # Initial State: Show the potential candidates for caching
        self.play(
            Create(cache_frame),
            Write(cache_label),
            FadeIn(heavy_matrices),
            FadeIn(light_latents),
            run_time=2
        )
        # Narration: "Crucially, during inference, we do not cache the expanded matrices."
        # Action: Attempt to move heavy matrices to cache, but fail/fade.
        heavy_copy = heavy_matrices.copy()
        self.play(
            heavy_copy.animate.move_to(cache_frame.get_center()),
            run_time=2
        )
        self.play(
            FadeOut(heavy_copy, scale=0.5),
            heavy_matrices.animate.set_opacity(0.3), # Dim the originals to show they are discarded/transient
            run_time=1.5
        )
        # Narration: "We only store the tiny compressed latent vector and the decoupled RoPE key."
        # Action: Move light latents into the cache
        target_pos_c = cache_frame.get_center() + LEFT * 0.5
        target_pos_k = cache_frame.get_center() + RIGHT * 0.5
        self.play(
            c_kv_group.animate.move_to(target_pos_c),
            k_r_group.animate.move_to(target_pos_k),
            run_time=2.5
        )
        # Narration: "This reduces the Key-Value cache size significantly..."
        # Action: Visual comparison. The cache frame shrinks to fit the small content.
        compressed_frame = Rectangle(width=2.5, height=3, color=GREEN).move_to(cache_frame.get_center())
        compressed_label = Text("Compressed", font_size=20, color=GREEN).next_to(compressed_frame, UP)
        self.play(
            ReplacementTransform(cache_frame, compressed_frame),
            ReplacementTransform(cache_label, compressed_label),
            run_time=2.5
        )
        # Visual indicator of memory savings (A bar chart going down)
        memory_bar_bg = Rectangle(width=0.5, height=3, color=WHITE).to_edge(RIGHT, buff=0.5)
        memory_fill_high = Rectangle(width=0.5, height=3, color=RED, fill_opacity=1).move_to(memory_bar_bg.get_center())
        memory_fill_low = Rectangle(width=0.5, height=0.5, color=GREEN, fill_opacity=1).align_to(memory_bar_bg, DOWN)
        memory_text = Text("RAM", font_size=16).next_to(memory_bar_bg, DOWN)
        self.play(FadeIn(memory_bar_bg), FadeIn(memory_fill_high), Write(memory_text), run_time=1)
        # Narration: "...enabling the model to handle massive contexts with minimal memory usage."
        # Action: Drop the memory bar and show final text
        final_text = Text("KV Cache Compressed", font_size=36, color=YELLOW).next_to(compressed_frame, DOWN, buff=0.5)
        self.play(
            Transform(memory_fill_high, memory_fill_low),
            Write(final_text),
            run_time=3
        )
        # Hold for final narration beat
        self.wait(3.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 18.02
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
