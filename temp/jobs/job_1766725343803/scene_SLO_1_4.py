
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

class MyScene(ThreeDScene):
    def construct(self):
        # NO HEADER - Handled by UI
        
        # --- PREMIUM STYLE CONFIG ---
        self.camera.background_color = "#0f172a" # Dark Slate (SaaS Look)
        Text.set_default(font="Arial", color=WHITE) # Sans-Serif Default
        
        # Style Constants (Available to AI)
        PRIMARY = "#3b82f6"   # Vibrant Blue
        SECONDARY = "#10b981" # Emerald Green
        ACCENT = "#8b5cf6"    # Violet
        TEXT_COLOR = "#f8fafc" # Off-white

        
        # Main Content
                # ---------------------------------------------------------
        # SCENE CONFIGURATION
        # ---------------------------------------------------------
        # Duration Goal: ~23 seconds
        # ---------------------------------------------------------
        # PHASE 1: The Growing Memory Stream (0s - 7s)
        # ---------------------------------------------------------
        # Visual: Blocks of data appearing rapidly to simulate a long chat history
        # Create a grid of "memory blocks"
        memory_blocks = VGroup()
        rows, cols = 4, 8
        for i in range(rows):
            for j in range(cols):
                block = Rectangle(
                    height=0.5, width=0.8, 
                    fill_color=BLUE_E, fill_opacity=0.7, 
                    stroke_color=BLUE_A, stroke_width=2
                )
                # Add some binary text inside to look like data
                text = MathTex(r"01", font_size=14, color=WHITE).move_to(block.get_center())
                group = VGroup(block, text)
                memory_blocks.add(group)
        # Arrange them in a grid
        memory_blocks.arrange_in_grid(rows=rows, cols=cols, buff=0.1)
        memory_blocks.move_to(ORIGIN)
        # Label for the growing memory
        memory_label = MathTex(r"\text{Standard KV Cache (Memory)}", font_size=36, color=BLUE)
        memory_label.next_to(memory_blocks, UP, buff=0.5)
        self.play(Write(memory_label), run_time=1, rate_func=smooth)
        # Animate blocks appearing sequentially to show accumulation
        self.play(
            LaggedStart(
                *[FadeIn(b, shift=RIGHT*0.1) for b in memory_blocks],
                lag_ratio=0.05
            ),
            run_time=4,
            rate_func=linear
        )
        # Add a "Heavy" indicator (red outline appearing)
        heavy_rect = SurroundingRectangle(memory_blocks, color=RED, buff=0.2)
        heavy_text = MathTex(r"\text{High VRAM Usage}", color=RED, font_size=24)
        heavy_text.next_to(heavy_rect, DOWN)
        self.play(Create(heavy_rect), FadeIn(heavy_text), run_time=1.5)
        self.wait(0.5)
        # ---------------------------------------------------------
        # PHASE 2: The Compression (7s - 14s)
        # ---------------------------------------------------------
        # Visual: Squeezing the blocks into a diamond core
        # Define the compressed core (Diamond shape)
        core_shape = Square(side_length=2).rotate(PI/4)
        core_shape.set_fill(TEAL, opacity=0.8).set_stroke(TEAL_A, width=4)
        core_glow = core_shape.copy().set_fill(opacity=0).set_stroke(TEAL, width=10, opacity=0.3)
        # Mathematical representation of compression inside the core
        core_symbol = MathTex(r"\mathbf{c}", font_size=60, color=WHITE).move_to(core_shape.get_center())
        compressed_core = VGroup(core_glow, core_shape, core_symbol)
        compressed_core.move_to(ORIGIN)
        # Narration: "DeepSeek compresses this memory..."
        # Remove the "Heavy" warnings first
        self.play(FadeOut(heavy_rect), FadeOut(heavy_text), run_time=0.5)
        # Transform the large grid into the small core
        # We also transform the label
        new_label = MathTex(r"\text{Latent Vector}", font_size=36, color=TEAL)
        new_label.next_to(compressed_core, UP, buff=0.5)
        self.play(
            ReplacementTransform(memory_blocks, compressed_core),
            ReplacementTransform(memory_label, new_label),
            run_time=3.5,
            rate_func=smooth
        )
        # Pulse the core to show it's active and dense
        self.play(
            core_glow.animate.set_stroke(width=20, opacity=0.5),
            rate_func=linear,
            run_time=0.5
        )
        self.play(
            core_glow.animate.set_stroke(width=10, opacity=0.3),
            rate_func=linear,
            run_time=0.5
        )
        # Equation for compression (Latent Attention)
        compression_eq = MathTex(
            r"\mathbf{c} = \text{Compress}(\mathbf{K}, \mathbf{V})", 
            font_size=32, color=YELLOW
        )
        compression_eq.next_to(compressed_core, DOWN, buff=0.5)
        self.play(Write(compression_eq), run_time=1.5)
        # ---------------------------------------------------------
        # PHASE 3: Fast Processing (14s - 20s)
        # ---------------------------------------------------------
        # Visual: New queries hitting the core and getting instant answers
        # Create a "Query" token
        query_token = Circle(radius=0.2, color=WHITE, fill_opacity=1, fill_color=WHITE)
        query_token.move_to(LEFT * 5)
        # Create a "Response" token
        response_token = Circle(radius=0.2, color=GREEN, fill_opacity=1, fill_color=GREEN)
        # Animation loop for fast processing
        # 1st Interaction
        self.play(query_token.animate.move_to(compressed_core.get_left()), run_time=0.8, rate_func=linear)
        # Flash core
        self.play(Indicate(core_shape, color=WHITE, scale_factor=1.1), run_time=0.3)
        # Response shoots out
        response_token.move_to(compressed_core.get_right())
        self.play(response_token.animate.move_to(RIGHT * 5), run_time=0.8, rate_func=linear)
        self.remove(query_token, response_token)
        # 2nd Interaction (Faster)
        query_token.move_to(LEFT * 5)
        self.play(query_token.animate.move_to(compressed_core.get_left()), run_time=0.5, rate_func=linear)
        self.play(Indicate(core_shape, color=WHITE, scale_factor=1.1), run_time=0.2)
        response_token.move_to(compressed_core.get_right())
        self.play(response_token.animate.move_to(RIGHT * 5), run_time=0.5, rate_func=linear)
        self.remove(query_token, response_token)
        # ---------------------------------------------------------
        # PHASE 4: Text Overlay & Conclusion (20s - 23.276s)
        # ---------------------------------------------------------
        # Clean up
        self.play(
            FadeOut(compression_eq),
            compressed_core.animate.scale(0.8).shift(UP * 1.5),
            new_label.animate.shift(UP * 1.5),
            run_time=1
        )
        # Final Text
        title = MathTex(r"\text{Multi-Head Latent Attention}", color=TEAL_A, font_size=48)
        subtitle = MathTex(r"\text{High Recall, Low Memory Cost}", color=WHITE, font_size=40)
        final_group = VGroup(title, subtitle).arrange(DOWN, buff=0.4)
        final_group.next_to(compressed_core, DOWN, buff=1.0)
        self.play(Write(title), run_time=1)
        self.play(FadeIn(subtitle, shift=UP * 0.2), run_time=1)
        self.wait(1.276)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 23.276
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
