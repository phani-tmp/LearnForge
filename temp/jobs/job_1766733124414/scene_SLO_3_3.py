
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
                # Scene 3: Efficient Memory Management: Multi-Head Latent Attention (MLA)
        # Duration: ~21 Seconds
        # 1. Setup Title
        title = MathTex(r"\text{DeepSeek-V3: Multi-Head Latent Attention (MLA)}", font_size=36, color=BLUE_B)
        title.to_edge(UP)
        # 2. Create the "Heavy" Data Blocks (Key and Value)
        # Representing large memory footprint with grids
        def create_memory_block(label, color, position):
            grid = VGroup(*[
                Square(side_length=0.2, fill_opacity=0.5, fill_color=color, stroke_width=1, stroke_color=WHITE)
                for _ in range(16)
            ]).arrange_in_grid(rows=4, cols=4, buff=0.05)
            border = Rectangle(height=grid.height + 0.2, width=grid.width + 0.2, color=color, stroke_width=2)
            text = MathTex(label, font_size=40, color=WHITE).next_to(border, UP)
            group = VGroup(border, grid, text)
            group.move_to(position)
            return group
        # Place K and V at top left and right
        key_block = create_memory_block(r"\mathbf{K} \text{ (Key)}", TEAL, UP * 1.5 + LEFT * 3)
        val_block = create_memory_block(r"\mathbf{V} \text{ (Value)}", GREEN, UP * 1.5 + RIGHT * 3)
        # 3. Create the Funnel (The Architecture)
        # A schematic representation of the compression layer
        funnel_body = Polygon(
            [-2, 1, 0], [2, 1, 0],   # Top width
            [0.5, -1, 0], [-0.5, -1, 0], # Bottom width
            color=BLUE_D, fill_color=BLUE_E, fill_opacity=0.3, stroke_width=2
        )
        funnel_label = MathTex(r"\text{MLA Compression}", font_size=24, color=BLUE_A).move_to(funnel_body.get_center())
        funnel_group = VGroup(funnel_body, funnel_label).move_to(DOWN * 0.5)
        # 4. Create the Latent Vector (The Result)
        # A dense, compact capsule
        latent_vector = VGroup(
            RoundedRectangle(corner_radius=0.2, height=0.6, width=2.5, fill_color=GOLD, fill_opacity=0.9, stroke_color=YELLOW),
            MathTex(r"\mathbf{c}_{KV} \text{ (Latent)}", font_size=30, color=BLACK)
        ).move_to(DOWN * 2.5)
        # 5. Explanatory Text (Efficiency Metrics)
        efficiency_text = MathTex(
            r"\text{KV Cache: } \approx 90\% \text{ Smaller}", 
            font_size=32, color=YELLOW
        ).next_to(latent_vector, DOWN, buff=0.5)
        # --- ANIMATION SEQUENCE ---
        # 0-3s: Intro Title and Schematic
        self.play(Write(title), run_time=1.5, rate_func=smooth)
        self.play(FadeIn(funnel_group, shift=UP), run_time=1.5, rate_func=smooth)
        # 3-7s: Show Heavy Inputs
        self.play(
            FadeIn(key_block, shift=RIGHT),
            FadeIn(val_block, shift=LEFT),
            run_time=2, 
            rate_func=smooth
        )
        self.wait(2)
        # 7-14s: The Compression (Zipping)
        # Move blocks into funnel and transform
        self.play(
            key_block.animate.move_to(funnel_group.get_top() + DOWN*0.5 + LEFT*0.5).scale(0.5),
            val_block.animate.move_to(funnel_group.get_top() + DOWN*0.5 + RIGHT*0.5).scale(0.5),
            run_time=2,
            rate_func=linear
        )
        # Flash effect inside funnel to represent computation
        flash = Rectangle(width=4, height=2, color=WHITE, fill_opacity=0.0).move_to(funnel_group)
        self.play(
            Flash(funnel_group, color=WHITE, flash_radius=1.5, line_length=0.2),
            key_block.animate.set_opacity(0),
            val_block.animate.set_opacity(0),
            run_time=1,
            rate_func=smooth
        )
        # 14-18s: Emergence of Latent Vector
        self.play(
            GrowFromCenter(latent_vector),
            run_time=1.5,
            rate_func=smooth
        )
        # Visualizing the "Dense" nature (pulsing)
        self.play(
            latent_vector.animate.scale(1.1),
            run_time=0.5,
            rate_func=smooth
        )
        self.play(
            latent_vector.animate.scale(1/1.1),
            run_time=0.5,
            rate_func=smooth
        )
        # 18-21s: Conclusion/Efficiency Stat
        self.play(Write(efficiency_text), run_time=1.5, rate_func=smooth)
        self.wait(1.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 20.9
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
