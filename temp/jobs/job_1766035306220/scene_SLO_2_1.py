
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
        # Scene 2: DeepSeek-V3 MLA: Low-Rank Joint Compression (c_KV) Mechanism - Part 1
        # Duration: ~17.036 seconds
        # Visuals: Token generation, massive KV tensor creation, Cache saturation.
        # 1. SETUP OBJECTS
        # Timeline at the bottom
        timeline = Line(start=LEFT * 6, end=RIGHT * 2, color=GREY).shift(DOWN * 3)
        timeline_label = Text("Sequence Length (T)", font_size=20, color=GREY).next_to(timeline, DOWN)
        # GPU Memory Container (The KV Cache)
        cache_height = 6
        cache_width = 3.5
        cache_box = Rectangle(height=cache_height, width=cache_width, color=WHITE, stroke_width=4)
        cache_box.shift(RIGHT * 4)
        cache_label = Text("GPU VRAM (KV Cache)", font_size=24).next_to(cache_box, UP)
        # Group for static elements
        static_layout = VGroup(timeline, timeline_label, cache_box, cache_label)
        # 2. INTRO ANIMATION (0s - 2s)
        self.play(Create(static_layout), run_time=1.5)
        self.wait(0.5)
        # 3. TOKEN GENERATION LOOP (2s - 12s)
        # We will simulate 5 tokens to fill the memory
        tokens = VGroup()
        stored_tensors = VGroup()
        num_tokens = 5
        # Starting position for tokens on timeline
        start_x = -5.5
        spacing_x = 1.5
        for i in range(num_tokens):
            # A. Create Token
            token_pos = np.array([start_x + (i * spacing_x), -3, 0])
            token = Circle(radius=0.3, color=WHITE, fill_opacity=1, fill_color=GREY_D)
            token.move_to(token_pos)
            token_text = Text(f"t{i+1}", font_size=16, color=BLACK).move_to(token.get_center())
            token_group = VGroup(token, token_text)
            tokens.add(token_group)
            # B. Generate Massive Key and Value Tensors (The "Bulky" visual)
            # Using 2D shapes with offset to simulate 3D blockiness
            # Key Tensor
            k_rect = Square(side_length=1.0, color=BLUE, fill_opacity=0.6)
            k_depth = Square(side_length=1.0, color=BLUE_E, fill_opacity=0.6).shift(UR * 0.2)
            k_label = Text("Key", font_size=18).move_to(k_rect)
            k_tensor = VGroup(k_depth, k_rect, k_label).next_to(token, UP, buff=0.5).shift(LEFT*0.6)
            # Value Tensor
            v_rect = Square(side_length=1.0, color=GREEN, fill_opacity=0.6)
            v_depth = Square(side_length=1.0, color=GREEN_E, fill_opacity=0.6).shift(UR * 0.2)
            v_label = Text("Value", font_size=18).move_to(v_rect)
            v_tensor = VGroup(v_depth, v_rect, v_label).next_to(token, UP, buff=0.5).shift(RIGHT*0.6)
            # Animate appearance (Pop up)
            self.play(
                FadeIn(token_group, shift=UP * 0.2),
                GrowFromCenter(k_tensor),
                GrowFromCenter(v_tensor),
                run_time=0.8
            )
            # C. Move to Cache
            # Calculate stack position in cache
            # Stack from bottom up
            stack_y_start = -2.5 # Bottom of cache container roughly
            stack_height = 1.0
            target_y = stack_y_start + (i * stack_height)
            # Create a flattened version for the cache (representing storage)
            # Key in cache
            k_stored = Rectangle(height=0.8, width=1.4, color=BLUE, fill_opacity=0.8)
            k_stored_txt = Text("K", font_size=16).move_to(k_stored)
            k_stored_grp = VGroup(k_stored, k_stored_txt)
            # Value in cache
            v_stored = Rectangle(height=0.8, width=1.4, color=GREEN, fill_opacity=0.8)
            v_stored_txt = Text("V", font_size=16).move_to(v_stored)
            v_stored_grp = VGroup(v_stored, v_stored_txt)
            # Position them side by side in the cache row
            row_group = VGroup(k_stored_grp, v_stored_grp).arrange(RIGHT, buff=0.1)
            row_group.move_to(np.array([4, target_y, 0])) # Move to cache x=4
            # Transformation Animation
            self.play(
                ReplacementTransform(k_tensor, k_stored_grp),
                ReplacementTransform(v_tensor, v_stored_grp),
                run_time=0.8
            )
            stored_tensors.add(row_group)
            # Short pause between tokens, decreasing as it speeds up slightly
            self.wait(0.2)
        # 4. SATURATION & BOTTLENECK (12s - 14s)
        # The container is now full. Turn everything RED to indicate bottleneck.
        bottleneck_text = Text("MEMORY SATURATION", font_size=36, color=RED, weight=BOLD)
        bottleneck_text.move_to(cache_box.get_center())
        bottleneck_bg = Rectangle(width=cache_width+0.2, height=1, color=BLACK, fill_opacity=0.8)
        bottleneck_bg.move_to(bottleneck_text)
        bottleneck_group = VGroup(bottleneck_bg, bottleneck_text)
        self.play(
            cache_box.animate.set_color(RED),
            stored_tensors.animate.set_color(RED_E),
            FadeIn(bottleneck_group, scale=1.2),
            run_time=1.5
        )
        # 5. FINAL TEXT OVERLAY (14s - 17s)
        # "Standard MHA: Linear Memory Growth"
        final_label = Text("Standard MHA: Linear Memory Growth", font_size=32, color=YELLOW)
        final_label.to_edge(UP, buff=1.0)
        final_label_bg = BackgroundRectangle(final_label, color=BLACK, fill_opacity=0.8)
        # Add a visual arrow pointing to the stack growing
        growth_arrow = Arrow(
            start=cache_box.get_bottom() + LEFT*2, 
            end=cache_box.get_top() + LEFT*2, 
            color=RED
        )
        growth_text = Text("O(T)", font_size=24, color=RED).next_to(growth_arrow, LEFT)
        self.play(
            FadeIn(final_label_bg),
            Write(final_label),
            Create(growth_arrow),
            Write(growth_text),
            run_time=2.0
        )
        self.wait(1.0)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 17.036
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
