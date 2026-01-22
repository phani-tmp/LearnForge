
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
        # 1. Setup Objects
        # Colors
        mla_color = TEAL
        cache_color = GREEN
        highlight_color = YELLOW
        text_color = WHITE
        # MLA Block (Left)
        mla_rect = Rectangle(width=3.0, height=4.5, color=mla_color, fill_opacity=0.2)
        mla_label = Text("MLA", font_size=48, weight=BOLD, color=mla_color)
        mla_label.move_to(mla_rect.get_center())
        mla_group = VGroup(mla_rect, mla_label).to_edge(LEFT, buff=1.0)
        # Cache Block (Next to MLA)
        # Constructing "c_KV + k_R" without LaTeX
        # c_KV
        c_char = Text("c", font="Times New Roman", slant=ITALIC, font_size=48)
        kv_sub = Text("KV", font="Arial", font_size=24).next_to(c_char, DR, buff=0.05).shift(UP * 0.15 + LEFT * 0.05)
        # +
        plus_char = Text("+", font_size=36).next_to(c_char, RIGHT, buff=0.6)
        # k_R
        k_char = Text("k", font="Times New Roman", slant=ITALIC, font_size=48).next_to(plus_char, RIGHT, buff=0.3)
        r_sub = Text("R", font="Arial", font_size=24).next_to(k_char, DR, buff=0.05).shift(UP * 0.15 + LEFT * 0.05)
        # Grouping the formula
        formula_group = VGroup(c_char, kv_sub, plus_char, k_char, r_sub)
        formula_group.arrange(RIGHT, aligned_edge=DOWN, buff=0.1)
        # Adjusting the plus sign manually to look centered
        plus_char.move_to((kv_sub.get_right() + k_char.get_left()) / 2 + UP * 0.2)
        cache_rect = Rectangle(width=4.0, height=2.0, color=cache_color, fill_opacity=0.15)
        formula_group.move_to(cache_rect.get_center())
        cache_title = Text("Compressed Cache", font_size=24, color=cache_color)
        cache_title.next_to(cache_rect, UP, buff=0.15)
        cache_group = VGroup(cache_rect, formula_group, cache_title)
        cache_group.next_to(mla_group, RIGHT, buff=0.5)
        # DeepSeek Logo & Summary (Right/Background)
        # Simulate a logo with a Hexagon and Text
        logo_hex = RegularPolygon(n=6, color=BLUE, fill_opacity=0.0).scale(0.8)
        logo_text_ds = Text("DeepSeek", font_size=60, weight=BOLD, color=BLUE)
        logo_text_v3 = Text("V3", font_size=60, weight=BOLD, color=BLUE).next_to(logo_text_ds, RIGHT)
        full_logo_text = VGroup(logo_text_ds, logo_text_v3).center()
        summary_line1 = Text("Efficient Inference", font_size=36, color=WHITE)
        summary_line2 = Text("via MLA", font_size=36, color=WHITE)
        summary_group = VGroup(summary_line1, summary_line2).arrange(DOWN, buff=0.2)
        right_content = VGroup(full_logo_text, summary_group).arrange(DOWN, buff=0.8)
        right_content.to_edge(RIGHT, buff=1.0)
        # 2. Animation Sequence (Total ~14.25s)
        # T=0.0s: Fade in MLA Block
        self.play(FadeIn(mla_group, shift=RIGHT), run_time=1.5)
        # T=1.5s: Reveal the Cache (The strategy)
        self.play(
            Create(cache_rect),
            Write(cache_title),
            FadeIn(formula_group, shift=UP),
            run_time=2.0
        )
        # T=3.5s: Bring in the DeepSeek Context (Performance claim)
        self.play(
            Write(full_logo_text),
            FadeIn(summary_group, shift=LEFT),
            run_time=2.0
        )
        # T=5.5s: Pulse the MLA block (Active Inference)
        # Simulate "Glowing" by creating a copy with higher opacity and scaling it
        glow_mla = mla_rect.copy().set_color(BLUE_A).set_stroke(width=8).set_opacity(0.5)
        self.play(
            Transform(mla_rect, glow_mla),
            mla_group.animate.scale(1.05),
            run_time=1.0
        )
        self.play(
            Transform(mla_rect, Rectangle(width=3.0, height=4.5, color=mla_color, fill_opacity=0.2).move_to(mla_group.get_center())),
            mla_group.animate.scale(1/1.05),
            run_time=1.0
        )
        # T=7.5s: Highlight the Cache (Memory Footprint)
        # "Significantly lighter memory footprint"
        self.play(
            cache_rect.animate.set_fill(cache_color, opacity=0.4).set_stroke(width=6),
            formula_group.animate.set_color(highlight_color),
            run_time=2.0
        )
        # T=9.5s: Connect the two concepts (Efficiency)
        # Draw an arrow from Cache to Summary
        arrow = Arrow(start=cache_rect.get_right(), end=summary_group.get_left(), color=highlight_color, buff=0.2)
        self.play(GrowArrow(arrow), run_time=1.5)
        # T=11.0s: Final pulsing hold for narration conclusion
        # "Enabling efficient inference at scale"
        self.play(
            Indicate(summary_group, color=highlight_color, scale_factor=1.1),
            Indicate(full_logo_text, color=BLUE_A),
            run_time=3.25
        )
        # Total time approx 14.25s
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 14.252
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
