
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
        # Create the "Old" Massive KV Cache representation (A large grid)
        # Represents high memory usage
        grid_rows = 8
        grid_cols = 6
        old_cache_squares = VGroup()
        for i in range(grid_rows):
            for j in range(grid_cols):
                sq = Square(side_length=0.4)
                sq.set_stroke(color=GREY, width=1)
                sq.set_fill(color=GREY, opacity=0.5)
                old_cache_squares.add(sq)
        old_cache_squares.arrange_in_grid(rows=grid_rows, cols=grid_cols, buff=0.1)
        old_label = Text("Standard KV Cache", font_size=24, color=GREY).next_to(old_cache_squares, UP)
        old_cache_group = VGroup(old_cache_squares, old_label)
        # Center standard cache initially
        old_cache_group.move_to(ORIGIN)
        # Animation 1: Show the massive grid
        # Narration: "This creates a highly efficient inference cache."
        self.play(FadeIn(old_cache_group), run_time=1.5)
        self.wait(0.5)
        # Create the "New" Efficient Cache components
        # 1. The compressed latent vector c_KV (A glowing node)
        c_kv_node = Circle(radius=0.5, color=YELLOW, fill_opacity=1)
        # Simulate glow with concentric circles
        glow1 = Circle(radius=0.6, color=YELLOW, stroke_opacity=0.5, stroke_width=2)
        glow2 = Circle(radius=0.7, color=YELLOW, stroke_opacity=0.2, stroke_width=2)
        c_kv_text = Text("c_KV", font_size=20, color=BLACK).move_to(c_kv_node)
        c_kv_group = VGroup(glow2, glow1, c_kv_node, c_kv_text)
        # 2. The decoupled rotary part k^R (A thin vector)
        k_r_rect = Rectangle(width=0.3, height=3.0, color=BLUE, fill_opacity=0.9)
        k_r_label = Text("k^R", font_size=24, color=BLUE).next_to(k_r_rect, UP)
        k_r_group = VGroup(k_r_rect, k_r_label)
        # Group the new efficient cache
        new_cache_group = VGroup(c_kv_group, k_r_group).arrange(RIGHT, buff=1.5)
        new_label = Text("Optimized RoPE Cache", font_size=24, color=WHITE).next_to(new_cache_group, UP, buff=0.5)
        full_new_system = VGroup(new_cache_group, new_label)
        # Animation 2: Move Old Cache to side and "Ghost" it, Reveal New Cache
        # Narration: "Instead of the massive grids from before..."
        self.play(
            old_cache_group.animate.scale(0.8).to_edge(LEFT).set_opacity(0.2),
            run_time=2.0
        )
        # Bring in the new system
        full_new_system.next_to(old_cache_group, RIGHT, buff=2.0)
        # Narration: "...we now only need to store the compressed latent vector..."
        self.play(
            FadeIn(new_label),
            GrowFromCenter(c_kv_group),
            run_time=2.0
        )
        # Highlight c_KV
        self.play(Indicate(c_kv_node, color=WHITE, scale_factor=1.2), run_time=1.0)
        # Narration: "...and the decoupled rotary part."
        self.play(
            GrowFromEdge(k_r_group, DOWN),
            run_time=2.0
        )
        # Visual Comparison Arrows
        arrow_memory = Arrow(start=old_cache_group.get_right(), end=full_new_system.get_left(), color=GREEN)
        save_text = Text("Massive Space Saving", font_size=20, color=GREEN).next_to(arrow_memory, UP)
        self.play(
            Create(arrow_memory),
            Write(save_text),
            run_time=1.5
        )
        # Final pulse to show efficiency
        self.play(
            c_kv_node.animate.set_fill(color=WHITE).set_color(WHITE),
            k_r_rect.animate.set_fill(color=TEAL),
            run_time=0.5
        )
        self.play(
            c_kv_node.animate.set_fill(color=YELLOW).set_color(YELLOW),
            k_r_rect.animate.set_fill(color=BLUE),
            run_time=0.5
        )
        self.wait(0.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 11.012
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
