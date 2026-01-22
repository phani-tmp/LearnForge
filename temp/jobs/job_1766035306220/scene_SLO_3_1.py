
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
        # Scene 3: Implementing De-coupled Rotary Positional Embeddings (RoPE) - Part 1
        # Focus: The Memory Bottleneck of the KV Cache
        # 1. Setup Static Elements: Transformer Block and Memory Bar
        # 2. Animation Loop: Tokens enter, generate K/V blocks, stack accumulates
        # 3. Memory Logic: Bar fills and turns red
        transformer_group = VGroup()
        # Draw the Transformer Block (Abstract representation)
        tf_box = Rectangle(width=3, height=4, color=BLUE, fill_opacity=0.2)
        tf_label = Text("Transformer\nBlock", font_size=24, color=BLUE).move_to(tf_box.get_center())
        transformer_group.add(tf_box, tf_label)
        transformer_group.to_edge(LEFT, buff=1)
        # Draw the Memory Usage Bar (Right side)
        mem_height = 6
        mem_width = 0.8
        mem_frame = Rectangle(width=mem_width, height=mem_height, color=WHITE)
        mem_frame.to_edge(RIGHT, buff=1)
        # The fill part of the memory bar (starts empty)
        mem_fill = Rectangle(width=mem_width, height=0.01, color=GREEN, fill_opacity=1)
        mem_fill.align_to(mem_frame, DOWN)
        mem_label = Text("VRAM Usage", font_size=20).next_to(mem_frame, UP)
        kv_cache_label = Text("KV Cache", font_size=24, color=GREY).next_to(transformer_group, RIGHT, buff=2).to_edge(UP, buff=2)
        # Initial Animation
        self.play(
            FadeIn(transformer_group),
            Create(mem_frame),
            Write(mem_label),
            Write(kv_cache_label),
            run_time=2
        )
        # List to hold the cached blocks
        cache_stack = VGroup()
        tokens = ["t1", "t2", "t3", "t4", "t5", "t6"]
        fill_colors = [GREEN, GREEN, YELLOW, ORANGE, RED, RED]
        # Simulation Loop
        for i, token_str in enumerate(tokens):
            # 1. Create Token
            token = Text(token_str, font_size=36)
            token.next_to(transformer_group, DOWN, buff=0.5)
            # 2. Token enters Transformer
            self.play(
                FadeIn(token, shift=UP),
                run_time=0.5
            )
            self.play(
                token.animate.move_to(tf_box.get_center()),
                tf_box.animate.set_fill(color=BLUE, opacity=0.5),
                run_time=0.5
            )
            # 3. Generate Key and Value Blocks
            # Visual: Two heavy blocks appearing
            k_block = Square(side_length=0.6, color=YELLOW, fill_opacity=0.8)
            k_text = Text("K", font_size=20, color=BLACK).move_to(k_block)
            k_group = VGroup(k_block, k_text)
            v_block = Square(side_length=0.6, color=TEAL, fill_opacity=0.8)
            v_text = Text("V", font_size=20, color=BLACK).move_to(v_block)
            v_group = VGroup(v_block, v_text)
            # Stack them vertically to represent one token's cache entry
            kv_pair = VGroup(k_group, v_group).arrange(RIGHT, buff=0.1)
            kv_pair.move_to(tf_box.get_center())
            # 4. Move to Cache Stack
            # Calculate target position
            target_pos = kv_cache_label.get_bottom() + DOWN * (0.8 + i * 0.7)
            self.play(
                tf_box.animate.set_fill(color=BLUE, opacity=0.2), # Reset box
                FadeOut(token), # Token processed
                kv_pair.animate.move_to(target_pos),
                run_time=0.8
            )
            cache_stack.add(kv_pair)
            # 5. Update Memory Bar
            # Calculate new height percentage
            percent_full = (i + 1) / len(tokens)
            new_height = mem_height * percent_full
            # Determine color
            new_color = fill_colors[i]
            # Create target fill rect
            new_fill = Rectangle(width=mem_width, height=new_height, color=new_color, fill_opacity=1)
            new_fill.align_to(mem_frame, DOWN)
            self.play(
                Transform(mem_fill, new_fill),
                run_time=0.5
            )
        # Final "Bottleneck" emphasis
        # Flash the red memory bar and the massive stack
        bottleneck_text = Text("MEMORY BOTTLENECK!", color=RED, font_size=36)
        bottleneck_text.move_to(ORIGIN)
        self.play(
            mem_fill.animate.set_color(RED),
            cache_stack.animate.set_color(RED),
            FadeIn(bottleneck_text),
            run_time=1.0
        )
        self.wait(2)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 13.196
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
