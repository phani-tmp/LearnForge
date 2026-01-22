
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
                # --- SCENE SETUP ---
        # Narration: "The result of all this innovation? Incredible cost efficiency."
        # Define the baseline for the graph
        baseline = Line(start=LEFT * 5, end=RIGHT * 5, color=GREY)
        baseline.shift(DOWN * 2)
        # 1. BAR GRAPH SETUP
        # Typical AI Cost Bar (Representing ~$100M for scale)
        # Height 6 units = $100M
        bar_typical = Rectangle(width=2.5, height=6, color=RED_E, fill_color=RED_E, fill_opacity=0.7)
        bar_typical.move_to(baseline.get_center() + LEFT * 3, aligned_edge=DOWN)
        label_typical = MathTex(r"\text{Typical LLM}", font_size=36).next_to(bar_typical, DOWN, buff=0.2)
        cost_typical = MathTex(r"> \$100 \text{ Million}", font_size=36).next_to(bar_typical, UP, buff=0.2)
        # DeepSeek Cost Bar ($5.6M)
        # Scale: (5.6 / 100) * 6 = 0.336 units height
        bar_ds = Rectangle(width=2.5, height=0.34, color=TEAL, fill_color=TEAL, fill_opacity=1)
        bar_ds.move_to(baseline.get_center() + RIGHT * 3, aligned_edge=DOWN)
        label_ds = MathTex(r"\text{DeepSeek-V3}", font_size=36).next_to(bar_ds, DOWN, buff=0.2)
        # Narration: "Training a model this powerful usually costs tens or hundreds of millions of dollars."
        self.play(Create(baseline), run_time=1, rate_func=smooth)
        self.play(
            GrowFromEdge(bar_typical, DOWN),
            Write(label_typical),
            run_time=2,
            rate_func=smooth
        )
        self.play(FadeIn(cost_typical, shift=UP), run_time=1)
        self.wait(1)
        # Narration: "DeepSeek-V3 was trained on nearly 15 trillion tokens..."
        # Add token context text
        token_text = MathTex(r"\approx 15 \text{ Trillion Tokens}", font_size=32, color=GREY_B)
        token_text.to_edge(UP).shift(DOWN * 1)
        self.play(Write(token_text), run_time=2)
        # Narration: "...for a total cost of just 5.6 million dollars."
        # Animate the tiny bar
        cost_ds_text = MathTex(r"\$5.576 \text{ Million}", color=GOLD, font_size=40)
        cost_ds_text.next_to(bar_ds, UP, buff=0.2)
        self.play(
            GrowFromEdge(bar_ds, DOWN),
            Write(label_ds),
            run_time=1.5,
            rate_func=smooth
        )
        self.play(
            Write(cost_ds_text),
            Indicate(cost_ds_text, color=GOLD, scale_factor=1.2),
            run_time=2
        )
        self.wait(2)
        # Narration: "It demonstrates that smart engineering and architectural breakthroughs..."
        # Transition to Model Card
        # Create a group for the graph to fade out
        graph_group = VGroup(baseline, bar_typical, label_typical, cost_typical, bar_ds, label_ds, cost_ds_text, token_text)
        # 2. MODEL CARD VISUAL
        card_rect = RoundedRectangle(corner_radius=0.3, height=6, width=5, color=BLUE_C, fill_color=BLACK, fill_opacity=0.9)
        card_title = MathTex(r"\textbf{DeepSeek-V3}", font_size=48, color=TEAL).move_to(card_rect.get_top() + DOWN * 0.8)
        separator = Line(LEFT*2, RIGHT*2, color=GREY).next_to(card_title, DOWN, buff=0.2)
        # List items
        item_math = MathTex(r"\text{Mathematics}", font_size=36).next_to(separator, DOWN, buff=0.5).shift(LEFT * 0.5)
        item_code = MathTex(r"\text{Coding}", font_size=36).next_to(item_math, DOWN, buff=0.5, aligned_edge=LEFT)
        item_know = MathTex(r"\text{Knowledge}", font_size=36).next_to(item_code, DOWN, buff=0.5, aligned_edge=LEFT)
        items_group = VGroup(item_math, item_code, item_know)
        # Checkmarks
        check_1 = MathTex(r"\checkmark", color=GREEN).next_to(item_math, RIGHT, buff=0.5)
        check_2 = MathTex(r"\checkmark", color=GREEN).next_to(item_code, RIGHT, buff=0.5)
        check_3 = MathTex(r"\checkmark", color=GREEN).next_to(item_know, RIGHT, buff=0.5)
        # Transition
        self.play(
            ReplacementTransform(graph_group, card_rect),
            FadeIn(card_title),
            Create(separator),
            run_time=2,
            rate_func=smooth
        )
        # Narration: "...can beat raw spending power, delivering the strongest open-source base model available today."
        self.play(
            Write(items_group),
            run_time=1.5
        )
        # Animate checks sequentially
        self.play(
            FadeIn(check_1, shift=LEFT),
            FadeIn(check_2, shift=LEFT),
            FadeIn(check_3, shift=LEFT),
            run_time=1.5,
            lag_ratio=0.3
        )
        # Final emphasis label
        final_label = MathTex(r"\text{UP Open-Source Model}", color=YELLOW, font_size=32)
        final_label.next_to(card_rect, DOWN, buff=0.2)
        self.play(Write(final_label), run_time=1)
        # Hold for final narration beat
        self.wait(5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 27.068
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
