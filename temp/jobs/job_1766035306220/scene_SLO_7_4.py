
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
        # Scene 7: Final Attention Score Calculation and Output Projection (Part 4)
        # Focus: KV Cache Reduction Visualization
        # 1. Setup Objects for MLA Cache (Compact)
        # c_KV (Compressed Latent) - Amber/Yellow
        ckv_box = Rectangle(width=2.5, height=0.8, color=YELLOW, fill_opacity=0.6)
        ckv_label = Text("c_KV", font_size=24, color=WHITE).move_to(ckv_box.get_center())
        ckv_group = VGroup(ckv_box, ckv_label)
        # k_R (Decoupled Positional Key) - Teal/Green (representing the spiral/rope component)
        kr_box = Rectangle(width=2.5, height=0.8, color=TEAL, fill_opacity=0.6)
        kr_label = Text("k_R", font_size=24, color=WHITE).move_to(kr_box.get_center())
        kr_group = VGroup(kr_box, kr_label)
        # Stack them to form the MLA Cache Unit
        mla_cache = VGroup(kr_group, ckv_group).arrange(DOWN, buff=0)
        mla_cache.move_to(ORIGIN)
        mla_label = Text("MLA Cache", font_size=30, color=YELLOW).next_to(mla_cache, DOWN)
        # 2. Setup Objects for Standard Cache (Massive)
        # A stack of many blue blocks to represent full Key/Value heads
        std_blocks = VGroup()
        for i in range(6):
            block = Rectangle(width=2.5, height=0.6, color=BLUE, fill_opacity=0.5)
            std_blocks.add(block)
        std_blocks.arrange(DOWN, buff=0)
        std_cache = std_blocks
        std_label = Text("Standard Cache", font_size=30, color=BLUE).next_to(std_cache, DOWN)
        # Group for positioning
        std_group = VGroup(std_cache, std_label)
        mla_group = VGroup(mla_cache, mla_label)
        # 3. Bar Graph Elements
        axes = VGroup(
            Line(start=DL + LEFT*2, end=DR + RIGHT*2, color=GREY), # X axis
            Line(start=DL + LEFT*2, end=UL + LEFT*2 + UP*2, color=GREY) # Y axis
        ).shift(DOWN * 1.5)
        y_label = Text("Memory Footprint", font_size=24, color=GREY).next_to(axes[1], UP)
        # Bars
        bar_std = Rectangle(width=2, height=5, color=BLUE, fill_opacity=0.8)
        bar_std.move_to(axes[0].point_from_proportion(0.25) + UP * 2.5)
        bar_std_label = Text("Standard", font_size=24).next_to(bar_std, DOWN)
        bar_mla = Rectangle(width=2, height=1, color=YELLOW, fill_opacity=0.8)
        bar_mla.move_to(axes[0].point_from_proportion(0.75) + UP * 0.5)
        bar_mla_label = Text("MLA", font_size=24).next_to(bar_mla, DOWN)
        # Final Text
        final_text = Text("Significant KV Cache Reduction", font_size=36, color=WHITE)
        final_text.to_edge(UP)
        # --- ANIMATION SEQUENCE ---
        # Step 1: Show the compact MLA Cache construction (3s)
        self.play(FadeIn(ckv_group, shift=UP), run_time=1)
        self.play(FadeIn(kr_group, shift=DOWN), run_time=1)
        self.play(Write(mla_label), run_time=1)
        # Step 2: Comparison Setup (Shift MLA right, Bring Standard Left) (3s)
        self.play(
            mla_group.animate.scale(0.8).move_to(RIGHT * 3.5),
            run_time=1.5
        )
        std_group.scale(0.8).move_to(LEFT * 3.5)
        self.play(
            FadeIn(std_group, shift=RIGHT),
            run_time=1.5
        )
        # Step 3: Transform into Bar Graph (4s)
        # We transform the visual stacks into the bars of the graph
        self.play(
            Create(axes),
            Write(y_label),
            ReplacementTransform(std_cache, bar_std),
            ReplacementTransform(std_label, bar_std_label),
            ReplacementTransform(mla_cache, bar_mla),
            ReplacementTransform(mla_label, bar_mla_label),
            run_time=2.5
        )
        # Highlight the difference
        arrow = Arrow(start=bar_std.get_right(), end=bar_mla.get_left(), color=RED)
        diff_text = Text("-90% Memory", font_size=24, color=RED).next_to(arrow, UP)
        self.play(
            GrowArrow(arrow),
            Write(diff_text),
            run_time=1.5
        )
        # Step 4: Final Conclusion (3s)
        self.play(
            Write(final_text),
            run_time=1.5
        )
        self.wait(1.7) # Pad to reach ~13.2s
        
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
