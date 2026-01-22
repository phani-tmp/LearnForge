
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
                # Scene 3: Efficient Thinking: Multi-Head Latent Attention (MLA) - Part 6
        # Duration: ~24 seconds
        # --- Section 1: Bar Chart Race (Comparison) ---
        # Time: 0s - 12s
        # 1. Define Axes
        x_axis = Line(start=DL + UP*1.5 + RIGHT, end=DR + UP*1.5 + LEFT, color=GREY)
        y_axis = Line(start=DL + UP*1.5 + RIGHT, end=DL + UP*6.5 + RIGHT, color=GREY)
        axes = VGroup(x_axis, y_axis)
        y_label = Text("Memory Usage (KV Cache)", font_size=24, color=WHITE)
        y_label.rotate(90 * DEGREES).next_to(y_axis, LEFT, buff=0.2)
        # 2. Define Bars (Standard vs MLA)
        bar_width = 1.8
        # Standard LLM Bar (High Memory)
        bar_std = Rectangle(width=bar_width, height=5.0, color=RED, fill_opacity=0.8)
        bar_std.move_to(x_axis.point_from_proportion(0.3) + UP * 2.5)
        bar_std.align_to(x_axis, DOWN)
        # DeepSeek-V3 Bar (Low Memory)
        bar_mla = Rectangle(width=bar_width, height=0.5, color=GREEN, fill_opacity=0.8)
        bar_mla.move_to(x_axis.point_from_proportion(0.7) + UP * 0.25)
        bar_mla.align_to(x_axis, DOWN)
        # Labels
        label_std = Text("Standard LLM", font_size=20, color=RED).next_to(bar_std, DOWN)
        label_mla = Text("DeepSeek-V3", font_size=20, color=GREEN).next_to(bar_mla, DOWN)
        # Group for chart
        chart_group = VGroup(axes, y_label, bar_std, bar_mla, label_std, label_mla)
        # Animation: Create Chart
        self.play(Create(axes), Write(y_label), run_time=1.0)
        self.play(
            GrowFromEdge(bar_std, DOWN),
            FadeIn(label_std, shift=UP*0.2),
            run_time=1.5,
            rate_func=smooth
        )
        self.play(
            GrowFromEdge(bar_mla, DOWN),
            FadeIn(label_mla, shift=UP*0.2),
            run_time=1.5,
            rate_func=smooth
        )
        # Animation: Highlight Difference
        brace = Brace(bar_std, RIGHT, color=RED)
        brace_text = brace.get_text("Heavy Cache").scale(0.7)
        self.play(GrowFromCenter(brace), Write(brace_text), run_time=1.0)
        self.wait(0.5)
        # Animation: Show Optimization
        # Arrow from UP of red to UP of green
        optim_arrow = Arrow(start=bar_std.get_top() + RIGHT*0.5, end=bar_mla.get_top() + UP*0.5, color=GOLD, buff=0.1)
        optim_label = MathTex(r"\text{Massive Reduction}", color=GOLD, font_size=32).next_to(optim_arrow, UP)
        self.play(Create(optim_arrow), Write(optim_label), run_time=1.5)
        # Show Benefits
        benefit_text = VGroup(
            Text("Larger Batches", font_size=28, color=BLUE),
            Text("Longer Context", font_size=28, color=BLUE)
        ).arrange(DOWN).next_to(bar_mla, UP, buff=1.0)
        self.play(
            FadeOut(brace), FadeOut(brace_text),
            ReplacementTransform(optim_label, benefit_text),
            FadeOut(optim_arrow),
            run_time=1.5
        )
        self.wait(1.5)
        # --- Section 2: Zoom Out & Logo Reveal ---
        # Time: 12s - 24s
        # Transition: Fade out chart
        self.play(
            FadeOut(chart_group),
            FadeOut(benefit_text),
            run_time=1.5
        )
        # Create Binary Background
        # Grid of 0s and 1s
        binary_group = VGroup()
        rows, cols = 10, 16
        for r in range(rows):
            row_group = VGroup()
            for c in range(cols):
                val = str(random.randint(0, 1))
                # Randomize opacity and color slightly for matrix effect
                opacity = 0.2 + random.random() * 0.3
                color = GREEN if random.random() > 0.2 else DARK_GREY
                digit = MathTex(val, color=color, font_size=36, fill_opacity=opacity)
                row_group.add(digit)
            row_group.arrange(RIGHT, buff=0.6)
            binary_group.add(row_group)
        binary_group.arrange(DOWN, buff=0.4).move_to(ORIGIN)
        # Create Logo
        logo_text = Text("DeepSeek-V3", font_size=64, weight="BOLD", color=WHITE)
        # Glow effect using stroke and opacity
        logo_glow = logo_text.copy().set_color(TEAL).set_opacity(0.4).set_stroke(width=8, color=TEAL)
        logo_group = VGroup(logo_glow, logo_text)
        # Final Caption
        final_caption = Text("Efficient Inference via MLA", font_size=40, color=YELLOW)
        final_caption.next_to(logo_group, DOWN, buff=1.2)
        # Animation: Background and Logo
        self.play(
            FadeIn(binary_group, lag_ratio=0.05), # Matrix rain feel
            run_time=2.0,
            rate_func=linear
        )
        self.play(
            FadeIn(logo_group, scale=0.5),
            run_time=1.5,
            rate_func=smooth
        )
        self.play(Write(final_caption), run_time=1.5)
        # Ambient Animation: Pulse Logo and Shift Background
        self.play(
            logo_glow.animate.scale(1.1).set_opacity(0.8),
            binary_group.animate.shift(DOWN * 0.5).set_opacity(0.15),
            run_time=2.5,
            rate_func=linear
        )
        self.play(
            logo_glow.animate.scale(1/1.1).set_opacity(0.4),
            run_time=2.0,
            rate_func=linear
        )
        self.wait(0.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 23.924
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
