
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
                # Scene 2: Core Architecture Explained - Part 8
        # Split screen comparison: Traditional vs DeepSeek-V3
        # Narration: "By combining this efficient memory compression from MLA with the smart, balanced specialization of DeepSeekMoE, V3 achieves top-tier performance..."
        # 1. Setup Split Screen
        separator = Line(UP * 4, DOWN * 4, color=GREY)
        left_title = Text("Traditional Model", font_size=32, color=GREY_B).move_to(UL + DOWN * 0.5 + RIGHT * 1.5)
        right_title = Text("DeepSeek-V3", font_size=32, color=TEAL).move_to(UR + DOWN * 0.5 + LEFT * 1.5)
        # 2. Left Side: Traditional (Dense/Slow)
        # Represented by a dense grid of squares
        dense_grid = VGroup(*[
            Square(side_length=0.2, fill_opacity=0.6, fill_color=GREY, stroke_width=1, color=WHITE)
            for _ in range(49)
        ]).arrange_in_grid(7, 7, buff=0.05).move_to(LEFT * 3.5 + UP * 0.5)
        # 3. Right Side: Components (MLA + MoE) -> V3
        # MLA: Compressed memory stack
        mla_rect = VGroup(*[
            Rectangle(height=0.15, width=1.2, fill_opacity=0.8, fill_color=BLUE, stroke_width=0)
            for _ in range(5)
        ]).arrange(DOWN, buff=0.05)
        mla_label = MathTex(r"\text{MLA}", font_size=24, color=BLUE).next_to(mla_rect, UP, buff=0.1)
        mla_group = VGroup(mla_rect, mla_label).move_to(RIGHT * 2 + UP * 0.5)
        # MoE: Sparse dots
        moe_dots = VGroup(*[
            Circle(radius=0.1, fill_opacity=0.8, fill_color=YELLOW, stroke_width=0)
            for _ in range(8)
        ]).arrange_in_grid(2, 4, buff=0.2)
        moe_label = MathTex(r"\text{MoE}", font_size=24, color=YELLOW).next_to(moe_dots, UP, buff=0.1)
        moe_group = VGroup(moe_dots, moe_label).move_to(RIGHT * 5 + UP * 0.5)
        # Merged V3 Object
        v3_hex = RegularPolygon(n=6, color=TEAL, fill_opacity=0.5).scale(1.5)
        v3_text = MathTex(r"\text{V3}", font_size=48, color=WHITE).move_to(v3_hex)
        v3_group = VGroup(v3_hex, v3_text).move_to(RIGHT * 3.5 + UP * 0.5)
        # 4. Metrics Setup
        # Left Metrics (Bad)
        l_cost_lbl = MathTex(r"\text{Cost}", font_size=28, color=RED).move_to(LEFT * 4.5 + DOWN * 2)
        l_speed_lbl = MathTex(r"\text{Speed}", font_size=28, color=RED).move_to(LEFT * 2.5 + DOWN * 2)
        l_cost_arr = Arrow(start=DOWN, end=UP, color=RED, buff=0).next_to(l_cost_lbl, UP).scale(0.8)
        l_speed_arr = Arrow(start=UP, end=DOWN, color=RED, buff=0).next_to(l_speed_lbl, UP).scale(0.8)
        left_metrics = VGroup(l_cost_lbl, l_speed_lbl, l_cost_arr, l_speed_arr)
        # Right Metrics (Good)
        r_cost_lbl = MathTex(r"\text{Cost}", font_size=28, color=GREEN).move_to(RIGHT * 2.5 + DOWN * 2)
        r_speed_lbl = MathTex(r"\text{Speed}", font_size=28, color=GREEN).move_to(RIGHT * 4.5 + DOWN * 2)
        r_cost_arr = Arrow(start=UP, end=DOWN, color=GREEN, buff=0).next_to(r_cost_lbl, UP).scale(0.8)
        r_speed_arr = Arrow(start=DOWN, end=UP, color=GREEN, buff=0).next_to(r_speed_lbl, UP).scale(0.8)
        right_metrics = VGroup(r_cost_lbl, r_speed_lbl, r_cost_arr, r_speed_arr)
        # 5. Final Screen
        final_logo = MathTex(r"\text{DeepSeek}", font_size=72, color=BLUE)
        final_slogan = Text("Efficiency meets Scale", font_size=36, gradient=(BLUE, TEAL)).next_to(final_logo, DOWN, buff=0.5)
        final_group = VGroup(final_logo, final_slogan)
        # --- Animations ---
        # Phase 1: Setup Split (0s - 3s)
        self.play(
            Create(separator),
            Write(left_title),
            FadeIn(dense_grid),
            run_time=1.5,
            rate_func=smooth
        )
        self.play(Write(right_title), run_time=1)
        # Phase 2: MLA + MoE -> V3 (3s - 8s)
        # Show components
        self.play(
            FadeIn(mla_group, shift=LEFT),
            FadeIn(moe_group, shift=RIGHT),
            run_time=2
        )
        self.wait(0.5)
        # Merge them
        self.play(
            ReplacementTransform(mla_group, v3_group),
            ReplacementTransform(moe_group, v3_group),
            run_time=2,
            rate_func=smooth
        )
        # Phase 3: Metrics Comparison (8s - 13s)
        self.play(
            FadeIn(left_metrics, shift=UP),
            FadeIn(right_metrics, shift=UP),
            run_time=2
        )
        # Pulse the V3 side to emphasize success
        self.play(
            v3_group.animate.scale(1.1).set_color(GREEN),
            run_time=1
        )
        self.play(
            v3_group.animate.scale(1/1.1).set_color(TEAL),
            run_time=1
        )
        self.wait(1)
        # Phase 4: Final Message (13s - 18s)
        self.play(
            FadeOut(separator),
            FadeOut(left_title),
            FadeOut(right_title),
            FadeOut(dense_grid),
            FadeOut(v3_group),
            FadeOut(left_metrics),
            FadeOut(right_metrics),
            run_time=1
        )
        self.play(
            Write(final_logo),
            run_time=1.5
        )
        self.play(
            FadeIn(final_slogan, shift=UP),
            run_time=1.5
        )
        self.wait(1)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 18.092
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
