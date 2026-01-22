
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
        # Create the main Transformer Block (Standard MHA)
        mha_frame = Rectangle(height=4.0, width=3.0, color=BLUE_E, fill_opacity=0.2)
        mha_label = Text("Standard\nMHA", font_size=36, color=WHITE)
        mha_group = VGroup(mha_frame, mha_label).to_edge(LEFT, buff=1.5)
        # Visualizing the input flow
        input_arrow = Arrow(start=LEFT, end=RIGHT, color=GREY).next_to(mha_group, LEFT)
        input_text = Text("Tokens", font_size=24, color=GREY).next_to(input_arrow, UP, buff=0.1)
        # Initial Animation: Show MHA Block
        self.play(
            Create(mha_frame),
            Write(mha_label),
            GrowArrow(input_arrow),
            FadeIn(input_text),
            run_time=2.0
        )
        self.wait(1)
        # Setup for KV Cache Visualization
        # We will stack blocks to the right
        cache_label = Text("KV Cache Storage", font_size=28, color=BLUE).next_to(mha_group, RIGHT, buff=2.0).to_edge(UP, buff=1.5)
        self.play(Write(cache_label), run_time=1.0)
        # Define the storage area base
        storage_base = Line(start=ORIGIN, end=RIGHT*3, color=WHITE).next_to(mha_group, RIGHT, buff=1.0).shift(DOWN * 2)
        self.play(Create(storage_base), run_time=0.5)
        # Create a group for the blocks to handle them together later
        kv_stack = VGroup()
        # Animation Loop: Stacking "Bulky" Data Blocks
        # Narration: "...generating long text requires storing massive Key and Value matrices..."
        # We create 6 blocks to simulate filling up memory
        block_colors = [BLUE_D, BLUE, BLUE_C, BLUE_B, BLUE_A, TEAL]
        for i in range(6):
            # Create a new block
            # Using Rectangle to represent data chunks (Keys/Values)
            new_block = Rectangle(
                height=0.6, 
                width=2.5, 
                fill_color=block_colors[i], 
                fill_opacity=0.8, 
                stroke_color=WHITE, 
                stroke_width=2
            )
            # Add text inside specifically for Key/Value
            kv_text = Text(f"K/V Token {i+1}", font_size=20, color=BLACK)
            block_group = VGroup(new_block, kv_text)
            # Position: Start at MHA, move to stack
            block_group.move_to(mha_group.get_center())
            # Calculate target position (stacking up)
            target_pos = storage_base.get_center() + UP * (0.35 + i * 0.65)
            # Animate the transfer
            self.play(
                block_group.animate.move_to(target_pos),
                run_time=0.8,
                rate_func=linear
            )
            kv_stack.add(block_group)
        # Narration: "...for every single token." -> Memory Full
        # Visual: The stack is now high. Pulse red warning.
        warning_box = Rectangle(
            width=3.5, 
            height=4.5, 
            color=RED, 
            stroke_width=6
        ).move_to(kv_stack.get_center())
        warning_text = Text("MEMORY FULL!", font_size=40, color=RED, weight="BOLD")
        warning_text.next_to(warning_box, UP, buff=0.2)
        warning_bg = BackgroundRectangle(warning_text, color=BLACK, fill_opacity=0.8)
        warning_group = VGroup(warning_bg, warning_text)
        footprint_text = Text("Heavy Memory Footprint", font_size=32, color=RED_C)
        footprint_text.next_to(storage_base, DOWN, buff=0.5)
        # Flash the warning
        self.play(
            Create(warning_box),
            FadeIn(warning_group),
            Write(footprint_text),
            kv_stack.animate.set_color(RED_E), # Turn the blue blocks red-ish
            run_time=1.5
        )
        # Pulsing effect for the warning
        self.play(
            warning_text.animate.scale(1.2),
            warning_box.animate.set_stroke(opacity=0.5),
            run_time=0.5
        )
        self.play(
            warning_text.animate.scale(1/1.2),
            warning_box.animate.set_stroke(opacity=1),
            run_time=0.5
        )
        # Hold final state
        self.wait(3.532)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 15.332
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
