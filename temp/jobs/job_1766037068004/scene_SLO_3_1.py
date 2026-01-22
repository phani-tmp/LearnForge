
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
        # Scene 3: Attention Calculation and Up-Projections (MLA Mechanism) - Part 1
        # Focus: The Bottleneck of Standard Transformers (KV Cache accumulation)
        # 1. Setup Transformer Block (Left)
        transformer_box = Rectangle(height=3.5, width=2.5, color=BLUE, fill_opacity=0.2)
        transformer_label = Text("Transformer\nBlock", font_size=24, color=BLUE_A).move_to(transformer_box.get_center())
        transformer_group = VGroup(transformer_box, transformer_label).to_edge(LEFT, buff=1.0)
        # 2. Setup VRAM Indicator (Right)
        vram_bar_bg = Rectangle(height=6, width=0.6, color=GREY, fill_opacity=0.1)
        vram_bar_fill = Rectangle(height=0.1, width=0.6, color=GREEN, fill_opacity=1.0)
        vram_bar_fill.align_to(vram_bar_bg, DOWN)
        vram_label = Text("VRAM Usage", font_size=20, color=WHITE).next_to(vram_bar_bg, UP)
        vram_group = VGroup(vram_bar_bg, vram_bar_fill, vram_label).to_edge(RIGHT, buff=1.0)
        # 3. Setup KV Cache Area (Center)
        cache_label = Text("KV Cache Memory", font_size=24, color=GREY_A).next_to(transformer_group, RIGHT, buff=1.5).to_edge(UP, buff=1.5)
        # A visual container for the cache
        cache_container = Rectangle(height=5, width=3, color=GREY_B, stroke_opacity=0.5).next_to(cache_label, DOWN, buff=0.2)
        cache_container.set_fill(BLACK, 0) # Transparent
        # Animation Sequence starts
        # Time: 0s - 2s
        self.play(
            Create(transformer_group),
            FadeIn(vram_group),
            run_time=1.5
        )
        self.play(FadeIn(cache_label), Create(cache_container), run_time=1.0)
        # Helper function to create a "3D" looking block
        def create_kv_block(index, total):
            # Base square
            face = Square(side_length=0.6, color=WHITE, fill_color=GREY_D, fill_opacity=1)
            # Text
            label = Text("KV", font_size=16, color=BLACK).move_to(face.get_center())
            # Side panel for 3D effect
            side = Polygon(
                face.get_corner(UR), face.get_corner(DR),
                face.get_corner(DR) + np.array([0.2, 0.2, 0]),
                face.get_corner(UR) + np.array([0.2, 0.2, 0]),
                color=GREY_B, fill_color=GREY_C, fill_opacity=1
            )
            # Top panel for 3D effect
            top = Polygon(
                face.get_corner(UR), face.get_corner(UL),
                face.get_corner(UL) + np.array([0.2, 0.2, 0]),
                face.get_corner(UR) + np.array([0.2, 0.2, 0]),
                color=GREY_B, fill_color=GREY_C, fill_opacity=1
            )
            block = VGroup(side, top, face, label)
            return block
        # 4. Loop: Accumulate Blocks and Fill VRAM
        # We will generate 8 blocks to fill the container and turn the bar red
        total_blocks = 8
        blocks_group = VGroup()
        # Initial arrow
        flow_arrow = Arrow(transformer_group.get_right(), cache_container.get_left(), color=YELLOW, buff=0.1)
        self.play(GrowArrow(flow_arrow), run_time=0.5)
        for i in range(total_blocks):
            # Calculate positions
            # Arrange in a grid inside the container
            row = i // 2
            col = i % 2
            # Create the block at the model
            new_block = create_kv_block(i, total_blocks)
            new_block.move_to(transformer_group.get_right())
            # Target position in cache
            # Calculate offset based on container center
            x_offset = -0.5 if col == 0 else 0.5
            y_offset = 1.5 - (row * 0.8) # Stack downwards
            target_pos = cache_container.get_center() + np.array([x_offset, y_offset, 0])
            # VRAM Logic
            progress = (i + 1) / total_blocks
            new_height = 6 * progress
            target_color = interpolate_color(GREEN, RED, progress)
            # Animate
            # 1. Block moves from model to cache
            # 2. VRAM bar grows simultaneously
            # Fixed: Replaced set_height(..., stretch=True) with stretch_to_fit_height(...)
            self.play(
                new_block.animate.move_to(target_pos),
                vram_bar_fill.animate.stretch_to_fit_height(new_height).align_to(vram_bar_bg, DOWN).set_color(target_color),
                run_time=0.8,
                rate_func=linear
            )
            blocks_group.add(new_block)
            # Slight pause to emphasize the "step-by-step" burden
            if i < total_blocks - 1:
                self.wait(0.2)
        # 5. Climax: Red Alert
        # Time: ~12s - 14.8s
        alert_text = Text("MEMORY BOTTLENECK", font_size=36, color=RED, weight=BOLD).move_to(cache_container.get_center())
        alert_bg = Rectangle(width=alert_text.width + 0.4, height=alert_text.height + 0.4, color=BLACK, fill_opacity=0.8).move_to(alert_text)
        self.play(
            FadeIn(alert_bg),
            Write(alert_text),
            vram_bar_fill.animate.set_color(RED),
            run_time=1.0
        )
        # Flash the problem areas
        self.play(
            Indicate(vram_group, color=RED),
            Indicate(blocks_group, color=RED),
            run_time=1.5
        )
        self.wait(1)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 14.804
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
