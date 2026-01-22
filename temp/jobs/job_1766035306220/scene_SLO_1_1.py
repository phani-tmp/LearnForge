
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
        # Scene 1: Visualizing the Standard Transformer Attention Block and KV Cache Constraints - Part 1
        # 1. Setup Static Elements
        # Transformer Block (The Processing Unit)
        transformer_block = Rectangle(height=3.5, width=2.5, color=BLUE, fill_opacity=0.2)
        transformer_block.move_to(LEFT * 2.5)
        block_label = Text("Attention\nBlock", font_size=24, color=BLUE_A).move_to(transformer_block.get_center())
        block_group = VGroup(transformer_block, block_label)
        # KV Cache Container (The Storage)
        cache_border = Rectangle(height=5.0, width=2.0, color=GREY)
        cache_border.move_to(RIGHT * 3.5)
        cache_title = Text("KV Cache", font_size=24, color=WHITE).next_to(cache_border, UP)
        # The Memory Usage Bar (Starts empty/small)
        memory_bar = Rectangle(height=0.1, width=2.0, color=GREEN, fill_opacity=0.8)
        memory_bar.align_to(cache_border, DOWN).match_x(cache_border)
        # Group for Cache elements
        cache_group = VGroup(cache_border, cache_title, memory_bar)
        # 2. Intro Animation (2 seconds)
        self.play(
            FadeIn(block_group, shift=UP),
            Create(cache_border),
            Write(cache_title),
            FadeIn(memory_bar),
            run_time=2.0
        )
        # 3. Token Stream Logic
        # We will simulate a stream of tokens entering the block
        num_tokens = 6
        token_start_pos = LEFT * 6.5
        tokens = VGroup()
        for i in range(num_tokens):
            t_box = Square(side_length=0.5, color=WHITE, fill_opacity=0.3)
            t_char = Text(f"T{i+1}", font_size=16)
            token = VGroup(t_box, t_char).move_to(token_start_pos + RIGHT * i * 0.8)
            tokens.add(token)
        self.play(FadeIn(tokens), run_time=1.0)
        # 4. Processing Loop (Generating K/V and Filling Cache)
        # This loop visualizes the "Explosion" of memory
        total_bar_height = 5.0
        height_increment = total_bar_height / num_tokens
        for i in range(num_tokens):
            current_token = tokens[i]
            # A. Move Token into Block
            self.play(
                current_token.animate.move_to(transformer_block.get_center()),
                run_time=0.5
            )
            # B. Generate K and V Matrices (Glowing Grids)
            # Visualizing "Massive Matrices"
            k_grid = VGroup(*[Square(side_length=0.15, fill_opacity=1, color=YELLOW) for _ in range(4)])
            k_grid.arrange_in_grid(rows=2, cols=2, buff=0.05)
            k_label = Text("K", font_size=16, color=YELLOW).next_to(k_grid, UP, buff=0.1)
            k_group = VGroup(k_grid, k_label).next_to(current_token, UP)
            v_grid = VGroup(*[Square(side_length=0.15, fill_opacity=1, color=TEAL) for _ in range(4)])
            v_grid.arrange_in_grid(rows=2, cols=2, buff=0.05)
            v_label = Text("V", font_size=16, color=TEAL).next_to(v_grid, UP, buff=0.1)
            v_group = VGroup(v_grid, v_label).next_to(current_token, DOWN)
            self.play(
                FadeIn(k_group, scale=0.5),
                FadeIn(v_group, scale=0.5),
                transformer_block.animate.set_stroke(color=YELLOW, width=4), # Flash effect
                run_time=0.4
            )
            self.play(transformer_block.animate.set_stroke(color=BLUE, width=2), run_time=0.1)
            # C. Move K/V to Cache and Fill Memory
            # Determine new bar properties
            new_height = (i + 1) * height_increment
            # Color turns red as it fills up
            new_color = GREEN
            if i > 2: new_color = ORANGE
            if i > 4: new_color = RED
            target_bar = Rectangle(height=new_height, width=2.0, color=new_color, fill_opacity=0.8)
            target_bar.align_to(cache_border, DOWN).match_x(cache_border)
            self.play(
                # Move matrices to cache
                k_group.animate.move_to(cache_border.get_center()).scale(0.5).set_opacity(0),
                v_group.animate.move_to(cache_border.get_center()).scale(0.5).set_opacity(0),
                # Move token away (processed)
                current_token.animate.move_to(transformer_block.get_right() + RIGHT * 0.5).set_opacity(0.2),
                # Grow the bar
                Transform(memory_bar, target_bar),
                run_time=0.8
            )
            # Cleanup temporary K/V groups to keep scene clean
            self.remove(k_group, v_group)
        # 5. The Bottleneck Realization
        warning_text = Text("Memory Bottleneck!", font_size=28, color=RED)
        warning_text.next_to(memory_bar, LEFT, buff=0.5)
        warning_arrow = Arrow(start=warning_text.get_right(), end=memory_bar.get_left(), color=RED)
        # Pulse the full red bar
        self.play(
            memory_bar.animate.set_color(RED),
            Write(warning_text),
            Create(warning_arrow),
            run_time=1.0
        )
        # Final pulse indicating stress
        self.play(
            memory_bar.animate.scale(1.05),
            rate_func=there_and_back,
            run_time=0.5
        )
        # Hold briefly
        self.wait(1.0)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 15.476
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
