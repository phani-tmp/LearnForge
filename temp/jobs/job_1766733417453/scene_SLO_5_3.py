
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
                # 1. SETUP OBJECTS
        # ----------------
        # Experts (Neural Network "Rooms")
        experts = VGroup(*[
            Square(side_length=1.2, color=BLUE_C, fill_opacity=0.2)
            for _ in range(3)
        ]).arrange(RIGHT, buff=2).shift(DOWN * 1.5)
        expert_labels = VGroup(*[
            Text(f"Expert {i+1}", font_size=18, color=WHITE).next_to(e, DOWN)
            for i, e in enumerate(experts)
        ])
        # Previous Scene Context: Red Warning Light
        warning_light = Circle(radius=0.4, color=RED, fill_opacity=0.8).move_to(experts[1].get_center() + UP * 2.5)
        warning_glow = Circle(radius=0.6, color=RED, fill_opacity=0.3).move_to(warning_light)
        warning_text = Text("Overload!", color=RED, font_size=24).next_to(warning_light, UP)
        warning_group = VGroup(warning_light, warning_glow, warning_text)
        # Title
        title = Text("DeepSeek Innovation: Auxiliary-Loss-Free Balancing", font_size=32, color=TEAL).to_edge(UP)
        # Score Bars (Raw Affinity) - Floating above experts
        # Initial state: equal heights
        score_bars = VGroup()
        for exp in experts:
            bar = Rectangle(width=0.4, height=1.0, color=BLUE, fill_opacity=0.8)
            bar.next_to(exp, UP, buff=0.2)
            score_bars.add(bar)
        score_label = Text("Raw Score", font_size=16, color=BLUE).next_to(score_bars[2], RIGHT, buff=0.5)
        # Bias Indicators (Green) - Next to experts/bars
        bias_indicators = VGroup()
        bias_values = VGroup()
        for exp in experts:
            # A vertical green bar representing the bias term
            b_bar = Rectangle(width=0.2, height=0.5, color=GREEN, fill_opacity=0.9)
            b_bar.next_to(exp, RIGHT, buff=0.1).align_to(exp, DOWN)
            bias_indicators.add(b_bar)
            # Value text
            val = MathTex(r"+0.0", color=GREEN, font_size=20).next_to(b_bar, UP, buff=0.1)
            bias_values.add(val)
        bias_main_label = Text("Bias", font_size=16, color=GREEN).next_to(bias_indicators[2], RIGHT, buff=0.2)
        # Equation
        equation = MathTex(
            r"\text{Logit} = \text{Affinity} + \text{Bias}",
            font_size=36
        ).next_to(title, DOWN, buff=0.5)
        # 2. ANIMATION SEQUENCE (Target: ~21.26s)
        # ---------------------------------------
        # [0s-2s] Intro: Show the problem (Warning Light)
        self.add(experts, expert_labels, warning_group)
        self.play(
            warning_glow.animate.scale(1.2),
            rate_func=linear,
            run_time=1.0
        )
        self.play(
            warning_glow.animate.scale(1/1.2),
            rate_func=linear,
            run_time=1.0
        )
        # [2s-5s] Transition: Warning gone, Title & Equation in
        self.play(
            FadeOut(warning_group),
            Write(title),
            run_time=1.5
        )
        self.play(
            Write(equation),
            run_time=1.5
        )
        # [5s-8s] Show Score Bars appearing
        self.play(
            GrowFromEdge(score_bars, DOWN),
            FadeIn(score_label),
            run_time=1.5
        )
        self.wait(1.5)
        # [8s-12s] The Innovation: Introduce Bias
        # "Instead of punishing... introduce a dynamic Bias term"
        self.play(
            FadeIn(bias_indicators),
            FadeIn(bias_values),
            FadeIn(bias_main_label),
            Indicate(equation[0][11:]), # Highlight "+ Bias"
            run_time=2.0
        )
        self.wait(2.0)
        # [12s-18s] Dynamic "Surge Pricing" Simulation
        # Scenario: Expert 2 gets popular (Blue bar grows), Bias (Green) drops to compensate
        # Define target states
        # Expert 2 raw score goes UP (high load)
        exp2_bar_target = Rectangle(width=0.4, height=2.5, color=BLUE, fill_opacity=0.8).move_to(score_bars[1].get_bottom() + UP*1.25)
        # Expert 2 Bias goes NEGATIVE (Red/Down) to balance
        exp2_bias_target = Rectangle(width=0.2, height=0.5, color=RED, fill_opacity=0.9).next_to(experts[1], RIGHT, buff=0.1).align_to(experts[1], DOWN).shift(DOWN*0.5)
        exp2_val_target = MathTex(r"-2.5", color=RED, font_size=20).next_to(exp2_bias_target, DOWN, buff=0.1)
        # Expert 1 & 3 Bias go UP (Green) to attract
        exp1_bias_target = Rectangle(width=0.2, height=1.0, color=GREEN, fill_opacity=0.9).next_to(experts[0], RIGHT, buff=0.1).align_to(experts[0], DOWN)
        exp1_val_target = MathTex(r"+1.2", color=GREEN, font_size=20).next_to(exp1_bias_target, UP, buff=0.1)
        exp3_bias_target = Rectangle(width=0.2, height=1.0, color=GREEN, fill_opacity=0.9).next_to(experts[2], RIGHT, buff=0.1).align_to(experts[2], DOWN)
        exp3_val_target = MathTex(r"+1.2", color=GREEN, font_size=20).next_to(exp3_bias_target, UP, buff=0.1)
        surge_text = Text("Surge Pricing Nudge", font_size=24, color=YELLOW).move_to(UP * 2)
        self.play(
            Transform(score_bars[1], exp2_bar_target),
            FadeIn(surge_text),
            run_time=2.0,
            rate_func=smooth
        )
        self.play(
            Transform(bias_indicators[1], exp2_bias_target),
            Transform(bias_values[1], exp2_val_target),
            Transform(bias_indicators[0], exp1_bias_target),
            Transform(bias_values[0], exp1_val_target),
            Transform(bias_indicators[2], exp3_bias_target),
            Transform(bias_values[2], exp3_val_target),
            run_time=2.5,
            rate_func=smooth
        )
        # [18s-21.26s] Result: Balanced Flow
        # Show small dots flowing to Expert 1 and 3 instead of 2
        dots = VGroup(*[Dot(color=YELLOW, radius=0.08) for _ in range(6)])
        dots.arrange(RIGHT, buff=0.5).move_to(UP * 0.5)
        # Paths: Curve from UP ORIGIN to Exp 1 and Exp 3
        path1 = Line(UP*0.5, experts[0].get_center())
        path3 = Line(UP*0.5, experts[2].get_center())
        # Animate dots flowing
        self.play(
            MoveAlongPath(dots[0], path1),
            MoveAlongPath(dots[1], path3),
            MoveAlongPath(dots[2], path1),
            MoveAlongPath(dots[3], path3),
            FadeOut(surge_text),
            run_time=3.0,
            rate_func=linear
        )
        self.wait(0.26)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 21.26
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
