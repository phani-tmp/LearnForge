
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
                # Scene 2: Natural Indicators: The Turmeric and Soap Experiment - Part 8
                # 1. Setup Layout
                divider = Line(UP * 3.5, DOWN * 3.5, color=GREY)
                # Left Side Elements (Lime Water)
                lime_title = Tex(r"Lime Water (Base)", color=TEAL).move_to(UL * 0.5 + UP * 2 + LEFT * 3.5)
                # Using a geometric representation for the turmeric paper strip
                turmeric_strip_left = Rectangle(height=4, width=1.2, color=WHITE, fill_color=YELLOW, fill_opacity=1)
                turmeric_strip_left.next_to(lime_title, DOWN, buff=0.5)
                # Dropper representation (Geometric)
                dropper_left = VGroup(
                    Rectangle(height=1.5, width=0.2, color=GREY, fill_opacity=1),
                    Circle(radius=0.3, color=GREY).move_to(DOWN * 0.75)
                ).arrange(DOWN, buff=0).next_to(turmeric_strip_left, UP, buff=1)
                drop_left = Circle(radius=0.15, color=WHITE, fill_opacity=0.8).move_to(dropper_left.get_bottom())
                # Right Side Elements (Lemon Juice)
                lemon_title = Tex(r"Lemon Juice (Acid)", color=YELLOW_A).move_to(UR * 0.5 + UP * 2 + RIGHT * 3.5)
                turmeric_strip_right = Rectangle(height=4, width=1.2, color=WHITE, fill_color=YELLOW, fill_opacity=1)
                turmeric_strip_right.next_to(lemon_title, DOWN, buff=0.5)
                dropper_right = dropper_left.copy().next_to(turmeric_strip_right, UP, buff=1)
                drop_right = Circle(radius=0.15, color=YELLOW_D, fill_opacity=0.8).move_to(dropper_right.get_bottom())
                # Grouping for clean animations
                left_group = VGroup(lime_title, turmeric_strip_left, dropper_left)
                right_group = VGroup(lemon_title, turmeric_strip_right, dropper_right)
                # 2. Animation Sequence
                # Initial Setup (approx 2s)
                self.play(Create(divider), run_time=1, rate_func=linear)
                self.play(
                    FadeIn(left_group),
                    FadeIn(right_group),
                    run_time=1.5,
                    rate_func=smooth
                )
                # Part 1: Lime Water Experiment (Sync: "Meeru intlo Sunnapu Neeru...") (~7s)
                # Drop falls
                self.play(
                    MoveAlongPath(drop_left, Line(dropper_left.get_bottom(), turmeric_strip_left.get_center())),
                    run_time=2,
                    rate_func=linear
                )
                # Reaction: Turns Red
                self.play(
                    FadeOut(drop_left, run_time=0.2),
                    turmeric_strip_left.animate.set_fill(RED),
                    run_time=2,
                    rate_func=smooth
                )
                # Hold for narration emphasis
                self.wait(3)
                # Part 2: Lemon Juice Experiment (Sync: "Kani, nimma rasam...") (~7s)
                # Drop falls
                self.play(
                    MoveAlongPath(drop_right, Line(dropper_right.get_bottom(), turmeric_strip_right.get_center())),
                    run_time=2,
                    rate_func=linear
                )
                # Reaction: Stays Yellow (No Change)
                self.play(
                    FadeOut(drop_right, run_time=0.2),
                    Flash(turmeric_strip_right, color=YELLOW, line_length=0.2), # Emphasize no change
                    run_time=1,
                    rate_func=smooth
                )
                self.wait(3)
                # Part 3: Results and Conclusion (~10s)
                # Indicators
                check_mark = MathTex(r"\checkmark", color=GREEN).scale(2).move_to(turmeric_strip_left.get_bottom() + DOWN * 0.8)
                cross_mark = MathTex(r"\times", color=RED).scale(2).move_to(turmeric_strip_right.get_bottom() + DOWN * 0.8)
                no_change_text = Tex(r"No Change", color=WHITE).scale(0.6).next_to(cross_mark, DOWN, buff=0.1)
                self.play(
                    Write(check_mark),
                    Write(cross_mark),
                    Write(no_change_text),
                    run_time=2,
                    rate_func=smooth
                )
                # Final Conclusion Text
                final_text = Tex(r"Acids do not change Turmeric colour", color=WHITE)
                # Fixed typo: SurroundingRectangleangle -> SurroundingRectangle
                final_text_bg = SurroundingRectangle(final_text, color=BLACK, fill_opacity=0.8, buff=0.2)
                final_group = VGroup(final_text_bg, final_text).move_to(DOWN * 3)
                self.play(
                    FadeIn(final_group),
                    run_time=2,
                    rate_func=smooth
                )
                # Final wait to reach ~25.988s total
                self.wait(5.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 5
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
