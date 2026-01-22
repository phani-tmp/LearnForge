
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
        # Scene 2: The De-coupled Rotary Positional Embeddings (RoPE) and Efficient Inference Caching - Part 1
        # Setup stylistic elements
        grid_color_k = BLUE
        grid_color_v = TEAL
        vram_empty_color = GREY_D
        vram_full_color = RED
        text_color = WHITE
        # 1. Setup Layout
        # VRAM Bar on the Right
        vram_frame = Rectangle(height=6, width=0.8, color=WHITE, stroke_width=2)
        vram_frame.to_edge(RIGHT, buff=1.0)
        vram_label = Text("VRAM Usage", font_size=20).next_to(vram_frame, DOWN)
        vram_fill = Rectangle(height=0.01, width=0.8, color=GREEN, fill_opacity=0.8, stroke_width=0)
        vram_fill.align_to(vram_frame, DOWN)
        # Attention Mechanism (Abstract representation)
        att_block = Rectangle(height=4, width=2.5, color=GREY, fill_opacity=0.2)
        att_block.to_edge(LEFT, buff=1.0)
        att_text = Text("Attention", font_size=24).move_to(att_block.get_center())
        # KV Cache Containers (Initially empty)
        # We will build these dynamically
        k_start_pos = att_block.get_right() + UP * 1.5 + RIGHT * 0.5
        v_start_pos = att_block.get_right() + DOWN * 1.5 + RIGHT * 0.5
        k_label = Text("Key Matrix (K)", font_size=24, color=grid_color_k).next_to(k_start_pos, UP, buff=0.5).align_to(att_block, RIGHT)
        v_label = Text("Value Matrix (V)", font_size=24, color=grid_color_v).next_to(v_start_pos, UP, buff=0.5).align_to(att_block, RIGHT)
        # Initial Animation: Setup
        self.play(
            Create(att_block),
            Write(att_text),
            Create(vram_frame),
            Write(vram_label),
            FadeIn(vram_fill),
            run_time=2
        )
        self.play(
            Write(k_label),
            Write(v_label),
            run_time=1.5
        )
        # 2. The Loop: Simulating Token Generation and Cache Accumulation
        # We will create columns of blocks representing vectors
        kv_cache_group = VGroup() # To hold all cache blocks
        num_steps = 8
        block_height = 2.0
        block_width = 0.4
        for i in range(num_steps):
            # Calculate progress for color and size
            progress = (i + 1) / num_steps
            # Create new Key Column
            k_col = VGroup(*[
                Square(side_length=block_width, fill_opacity=0.6, fill_color=grid_color_k, stroke_width=1, stroke_color=WHITE)
                for _ in range(5) # 5 dimensions
            ]).arrange(DOWN, buff=0)
            # Create new Value Column
            v_col = VGroup(*[
                Square(side_length=block_width, fill_opacity=0.6, fill_color=grid_color_v, stroke_width=1, stroke_color=WHITE)
                for _ in range(5)
            ]).arrange(DOWN, buff=0)
            # Position them
            # Shift based on iteration to stack horizontally
            offset = RIGHT * (i * block_width)
            k_col.move_to(k_start_pos + offset, aligned_edge=UL)
            v_col.move_to(v_start_pos + offset, aligned_edge=UL)
            # Add to main group
            kv_cache_group.add(k_col, v_col)
            # VRAM Logic
            new_fill_height = 6 * progress
            new_color = interpolate_color(GREEN, RED, progress)
            # Animate: 
            # 1. Token "processing" (flash in attention)
            # 2. Cache appearing
            # 3. VRAM growing
            self.play(
                att_block.animate.set_stroke(color=YELLOW, width=4),
                run_time=0.2
            )
            self.play(
                att_block.animate.set_stroke(color=GREY, width=2),
                FadeIn(k_col, shift=RIGHT * 0.2),
                FadeIn(v_col, shift=RIGHT * 0.2),
                vram_fill.animate.stretch_to_fit_height(new_fill_height, about_edge=DOWN).set_color(new_color),
                run_time=0.8,
                rate_func=linear
            )
        # 3. Highlight the Bottleneck
        # Group the cache for a collective label
        brace = Brace(kv_cache_group, RIGHT)
        cache_label = Text("Standard KV Cache", font_size=24, color=RED).next_to(brace, RIGHT)
        bottleneck_text = Text("Memory Bottleneck", font_size=20, color=RED).next_to(cache_label, DOWN)
        # Flash the VRAM bar to emphasize it's full
        self.play(
            Create(brace),
            Write(cache_label),
            Indicate(vram_fill, color=RED, scale_factor=1.05),
            run_time=2
        )
        self.play(
            Write(bottleneck_text),
            run_time=1.5
        )
        # 4. Final Pause / Transition state
        # Slight fade out of attention block to focus on the cache problem
        self.play(
            att_block.animate.set_opacity(0.1),
            att_text.animate.set_opacity(0.5),
            kv_cache_group.animate.set_stroke(width=2, color=YELLOW), # Highlight the grid lines
            run_time=2
        )
        self.wait(1.244) # Pad to reach exactly ~16.244s
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 16.244
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
