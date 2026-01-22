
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
        # Scene 6: Optimization: Absorbed Matrix Multiplications - Part 1
        # Focus: The Bottleneck of KV Cache
        # Setup objects
        # Transformer Block (Left Center)
        transformer_block = RoundedRectangle(corner_radius=0.15, height=3.5, width=2.5, color=BLUE)
        transformer_block.set_fill(BLUE, opacity=0.1)
        transformer_block.set_stroke(width=4)
        block_label = Text("Transformer\nBlock", font_size=20, color=BLUE_A).move_to(transformer_block)
        block_group = VGroup(transformer_block, block_label).shift(LEFT * 3)
        # KV Cache Container (Right)
        cache_height = 5.0
        cache_width = 2.5
        cache_container = Rectangle(height=cache_height, width=cache_width, color=GREEN)
        cache_container.to_edge(RIGHT, buff=1.0)
        cache_label = Text("KV Cache", font_size=24, color=WHITE).next_to(cache_container, UP)
        memory_label = Text("GPU Memory", font_size=16, color=GREY).next_to(cache_container, DOWN)
        # Memory Fill Bar (starts empty at bottom of container)
        mem_fill = Rectangle(height=0.01, width=cache_width, color=GREEN, fill_opacity=0.4)
        mem_fill.align_to(cache_container, DOWN).align_to(cache_container, LEFT)
        mem_fill.set_stroke(width=0)
        self.add(mem_fill) # Add to scene so it can be animated
        # Initialize Scene
        self.play(
            FadeIn(block_group),
            Create(cache_container),
            Write(cache_label),
            Write(memory_label),
            run_time=2
        )
        # Helper function to create pseudo-3D matrix
        def create_bulky_matrix(label_char, color):
            face = Square(side_length=0.5, color=color, fill_opacity=0.3)
            text = Text(label_char, font_size=20, color=WHITE).move_to(face)
            # 3D depth lines
            depth = 0.15
            offset = UR * depth
            back_face = Square(side_length=0.5, color=color, fill_opacity=0).shift(offset)
            # Connecting lines
            lines = VGroup()
            for corner in [UL, UR, DR, DL]:
                lines.add(Line(face.get_corner(corner), face.get_corner(corner) + offset, color=color, stroke_width=1))
            return VGroup(back_face, lines, face, text)
        # Animation Loop: Processing Tokens
        num_tokens = 6
        matrices_in_cache = VGroup()
        for i in range(num_tokens):
            # 1. Token flows in
            token = Circle(radius=0.1, color=YELLOW, fill_opacity=1)
            # token.set_shadow(0.5) # Removed to prevent potential AttributeError in standard Manim
            token.move_to(LEFT * 7) # Start off screen left
            # Move token to block
            self.play(token.animate.move_to(block_group.get_left()), run_time=0.8, rate_func=linear)
            self.remove(token) # Absorb token
            # Block glows to show processing
            self.play(
                transformer_block.animate.set_fill(BLUE, opacity=0.4).set_stroke(color=WHITE),
                run_time=0.2
            )
            self.play(
                transformer_block.animate.set_fill(BLUE, opacity=0.1).set_stroke(color=BLUE),
                run_time=0.2
            )
            # 2. Generate Key and Value Matrices
            k_matrix = create_bulky_matrix("K", YELLOW)
            v_matrix = create_bulky_matrix("V", TEAL)
            kv_group = VGroup(k_matrix, v_matrix).arrange(DOWN, buff=0.1)
            kv_group.move_to(block_group.get_center())
            # 3. Move Matrices to Cache
            target_pos = cache_container.get_bottom() + UP * (0.4 + i * 0.7) + RIGHT * 0.5 # Stack up
            # Slightly offset K and V in the stack
            target_k = target_pos + LEFT * 0.5
            target_v = target_pos + RIGHT * 0.5
            self.play(
                k_matrix.animate.move_to(target_k),
                v_matrix.animate.move_to(target_v),
                run_time=0.8,
                rate_func=rate_functions.ease_out_cubic # Fixed NameError by using rate_functions module
            )
            matrices_in_cache.add(k_matrix, v_matrix)
            # 4. Update Memory Fill Visuals
            fill_ratio = (i + 1) / num_tokens
            new_height = cache_height * fill_ratio
            # Color interpolation: Green -> Yellow -> Red
            if fill_ratio < 0.5:
                current_color = GREEN
            elif fill_ratio < 0.8:
                current_color = YELLOW
            else:
                current_color = RED
            # Animate memory filling up
            self.play(
                mem_fill.animate.stretch_to_fit_height(new_height, about_edge=DOWN).set_color(current_color),
                cache_container.animate.set_color(current_color),
                run_time=0.5
            )
        # Final State: Memory Bottleneck
        warning_text = Text("MEMORY BOTTLENECK", font_size=28, color=RED, weight=BOLD)
        warning_text.move_to(UP * 2.5)
        warning_box = SurroundingRectangle(warning_text, color=RED, buff=0.2)
        self.play(
            mem_fill.animate.set_fill(RED, opacity=0.8),
            transformer_block.animate.set_color(GREY), # Block dims as it waits
            FadeIn(warning_text),
            Create(warning_box)
        )
        # Flash the cache to emphasize the problem
        self.play(
            cache_container.animate.set_stroke(width=8, color=RED),
            run_time=0.5
        )
        self.play(
            cache_container.animate.set_stroke(width=4, color=RED),
            run_time=0.5
        )
        self.wait(2)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 18.116
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
