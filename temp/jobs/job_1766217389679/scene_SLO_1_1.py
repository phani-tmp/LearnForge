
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
        # --- SECTION 1: RAISE & RUNWAY (0-6s) ---
        # Split screen setup
        separator = Line(UP * 3.5, DOWN * 3.5, color=GREY_C)
        # Left Side: The Raise
        raise_group = VGroup()
        raise_amount = Text("$200K", font_size=72, color=GREEN)
        raise_label = Text("Raise", font_size=36, color=WHITE).next_to(raise_amount, DOWN)
        raise_group.add(raise_amount, raise_label).move_to(LEFT * 3.5)
        # Right Side: The Runway
        runway_group = VGroup()
        runway_title = Text("Runway Goal", font_size=36).move_to(RIGHT * 3.5 + UP * 1)
        # Progress Bar Construction
        bar_width = 4
        bar_outline = Rectangle(width=bar_width, height=0.6, color=WHITE)
        bar_fill = Rectangle(width=0.01, height=0.6, color=BLUE, fill_opacity=1)
        bar_fill.align_to(bar_outline, LEFT)
        months_label = Text("0 Months", font_size=24).next_to(bar_outline, DOWN)
        runway_group.add(runway_title, bar_outline, bar_fill, months_label).move_to(RIGHT * 3.5)
        # Animation 1: Setup
        self.play(Create(separator), run_time=1)
        self.play(
            Write(raise_group),
            FadeIn(runway_group),
            run_time=1.5
        )
        # Animation 2: Fill Progress Bar
        # Target state for fill
        target_fill = Rectangle(width=bar_width, height=0.6, color=BLUE, fill_opacity=1)
        target_fill.align_to(bar_outline, LEFT).move_to(bar_fill.get_center() + RIGHT * (bar_width/2))
        # Target state for text
        target_text = Text("15 Months", font_size=24).move_to(months_label.get_center())
        self.play(
            Transform(bar_fill, target_fill),
            Transform(months_label, target_text),
            run_time=3.5
        )
        # --- SECTION 2: VALUATION COMPARISON (6-14s) ---
        # Clean up Section 1
        self.play(
            FadeOut(raise_group),
            FadeOut(runway_group),
            FadeOut(separator),
            run_time=1
        )
        # Chart Setup
        chart_baseline = Line(LEFT * 4, RIGHT * 4, color=WHITE).shift(DOWN * 2)
        # Market Value Bar (High)
        val_market_bar = Rectangle(width=2, height=6, color=GREY_B, fill_opacity=0.5)
        val_market_bar.align_to(chart_baseline, DOWN).shift(LEFT * 2)
        val_market_text = Text("$4-5M", font_size=32).next_to(val_market_bar, UP)
        val_market_sub = Text("Market Val", font_size=24, color=GREY).next_to(val_market_text, UP)
        # Strategic Value Bar (Low/Highlighted)
        val_strat_bar = Rectangle(width=2, height=2, color=GREEN, fill_opacity=0.9)
        val_strat_bar.align_to(chart_baseline, DOWN).shift(RIGHT * 2)
        val_strat_text = Text("$1.5M", font_size=32, color=GREEN).next_to(val_strat_bar, UP)
        val_strat_sub = Text("Strategic Val", font_size=24, color=GREEN).next_to(val_strat_text, UP)
        # Animation 3: Show Chart
        self.play(Create(chart_baseline), run_time=0.5)
        self.play(
            GrowFromEdge(val_market_bar, DOWN),
            FadeIn(val_market_text),
            FadeIn(val_market_sub),
            run_time=1.5
        )
        self.wait(0.5)
        self.play(
            GrowFromEdge(val_strat_bar, DOWN),
            FadeIn(val_strat_text),
            FadeIn(val_strat_sub),
            run_time=1.5
        )
        # Highlight the strategic offer
        highlight_box = SurroundingRectangle(VGroup(val_strat_bar, val_strat_sub), color=YELLOW, buff=0.2)
        self.play(Create(highlight_box), run_time=1)
        self.wait(1)
        # --- SECTION 3: STRUCTURE OPTIONS (14-19s) ---
        # Transition
        chart_group = VGroup(
            chart_baseline, val_market_bar, val_market_text, val_market_sub,
            val_strat_bar, val_strat_text, val_strat_sub, highlight_box
        )
        # Create Options Visuals
        option_1 = VGroup(
            Circle(radius=1, color=BLUE),
            Text("SAFE", font_size=32)
        ).move_to(LEFT * 3)
        option_2 = VGroup(
            Circle(radius=1, color=BLUE),
            Text("Equity", font_size=32)
        ).move_to(RIGHT * 3)
        flexible_text = Text("Flexible Structure", font_size=40).to_edge(UP)
        self.play(
            ReplacementTransform(chart_group, VGroup(option_1, option_2)),
            Write(flexible_text),
            run_time=2
        )
        # Pulse animation for options
        self.play(
            option_1.animate.scale(1.1),
            option_2.animate.scale(1.1),
            run_time=1
        )
        self.play(
            option_1.animate.scale(0.909), # Return to 1.0
            option_2.animate.scale(0.909),
            run_time=1
        )
        # --- SECTION 4: PARTNERSHIP FIRST (19-24s) ---
        # Final Overlay
        final_text = Text("Partnership First", font_size=64, color=YELLOW)
        final_sub = Text("Long-term Alignment > Headline Price", font_size=28, color=WHITE).next_to(final_text, DOWN)
        final_group = VGroup(final_text, final_sub)
        # Background rectangle for text pop
        bg_rect = Rectangle(width=10, height=3, color=BLACK, fill_opacity=0.8).move_to(ORIGIN)
        self.play(
            FadeIn(bg_rect),
            Write(final_group),
            run_time=2
        )
        self.wait(2)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 23.972
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
