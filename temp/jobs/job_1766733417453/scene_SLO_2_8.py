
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
                # --- ASSETS SETUP ---
        # 1. Fine Shards (Fine-grained experts)
        # A collection of thin vertical rectangles, colored Blue/Teal
        shards = VGroup(*[
            Rectangle(height=0.8, width=0.15, fill_color=BLUE_C, fill_opacity=0.9, stroke_width=0)
            for _ in range(6)
        ]).arrange(RIGHT, buff=0.1)
        shards.move_to(UL * 2 + RIGHT) # Position UP-Left area
        # 2. Shared Pillar (Shared expert foundation)
        # A solid, glowing pillar, colored Gold
        pillar = Rectangle(height=2.5, width=0.6, fill_color=GOLD_C, fill_opacity=1.0, stroke_width=0)
        pillar.move_to(DL * 2 + RIGHT) # Position DOWN-Left area
        # 3. Memory Blocks (Compressed memory)
        # A grid of small squares, colored Maroon/Red
        memory_blocks = VGroup(*[
            Square(side_length=0.2, fill_color=MAROON_B, fill_opacity=0.9, stroke_width=0)
            for _ in range(16)
        ]).arrange_in_grid(4, 4, buff=0.05)
        memory_blocks.move_to(RIGHT * 3) # Position Right area
        # 4. DeepSeek Logo Group
        # Hexagon with text to represent the unified model
        logo_hex = RegularPolygon(n=6, color=TEAL_D, fill_opacity=0.2).scale(1.5)
        logo_border = RegularPolygon(n=6, color=TEAL_B, stroke_width=4).scale(1.5)
        logo_text_obj = MathTex(r"\text{DeepSeek-V3}", font_size=42, color=WHITE).move_to(logo_hex)
        logo_group = VGroup(logo_hex, logo_border, logo_text_obj)
        logo_group.move_to(ORIGIN)
        # 5. Graph Elements
        # Axes setup
        axes = Axes(
            x_range=[0, 6, 1],
            y_range=[0, 6, 1],
            x_length=8,
            y_length=4.5,
            axis_config={"include_tip": True, "color": GREY_B},
        ).to_edge(DOWN, buff=0.5)
        x_label = axes.get_x_axis_label(Text("Scale", font_size=20))
        y_label = axes.get_y_axis_label(Text("Value", font_size=20))
        # Performance Curve: Logarithmic growth (Green)
        perf_curve = axes.plot(lambda x: 5.5 * (1 - np.exp(-0.7 * x)), color=GREEN, x_range=[0, 6])
        perf_text = Text("Performance", font_size=24, color=GREEN).next_to(perf_curve.get_end(), UP + LEFT)
        # Cost Curve: Exponential decay (Red)
        cost_curve = axes.plot(lambda x: 4 * np.exp(-0.5 * x) + 0.5, color=RED, x_range=[0, 6])
        cost_text = Text("Training Cost", font_size=24, color=RED).next_to(cost_curve.get_end(), RIGHT)
        # 6. Final Text
        trifecta_text = MathTex(r"\text{High Performance, Low Cost}", font_size=56, color=YELLOW)
        trifecta_text.set_stroke(BLACK, 5, background=True) # Outline for readability
        trifecta_text.move_to(ORIGIN)
        # --- ANIMATION SEQUENCE ---
        # 0-4.5s: Composite shot, elements fade in
        # Narration: "By combining these fine-grained experts..."
        self.play(FadeIn(shards, shift=DOWN), run_time=1.5)
        # Narration: "...the shared expert foundation..."
        self.play(FadeIn(pillar, shift=RIGHT), run_time=1.5)
        # Narration: "...and this advanced memory compression..."
        self.play(FadeIn(memory_blocks, shift=LEFT), run_time=1.5)
        # 4.5-7.5s: Merge into Logo
        # Narration: "...DeepSeek-V3 achieves a rare trifecta."
        all_parts = VGroup(shards, pillar, memory_blocks)
        self.play(
            ReplacementTransform(all_parts, logo_group),
            run_time=2.5,
            rate_func=smooth
        )
        self.wait(0.5)
        # 7.5-9.5s: Logo moves up, Graph setup
        # Narration: "It matches the performance of UP-tier closed-source models..."
        self.play(
            logo_group.animate.scale(0.6).to_edge(UP, buff=0.2),
            Create(axes),
            Write(x_label),
            Write(y_label),
            run_time=2.0
        )
        # 9.5-13.5s: Graph lines appearing
        # Narration: "...maintains incredibly low training costs..."
        self.play(
            Create(perf_curve),
            Write(perf_text),
            run_time=2.0,
            rate_func=linear
        )
        # Narration: "...and runs efficiently enough to be practical."
        self.play(
            Create(cost_curve),
            Write(cost_text),
            run_time=2.0,
            rate_func=linear
        )
        # 13.5-17.5s: Final Text
        # Narration: "It is a masterclass in architectural optimization."
        self.play(
            Write(trifecta_text),
            run_time=2.0
        )
        # 17.5-21.86s: Hold and Flourish
        self.play(
            Indicate(trifecta_text, scale_factor=1.1, color=GOLD),
            run_time=2.0
        )
        self.wait
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 21.86
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
