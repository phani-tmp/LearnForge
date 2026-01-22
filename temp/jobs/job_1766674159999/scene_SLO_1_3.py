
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
        # 1. Setup Objects
        # Vector A (Left)
        a_val_top = 2
        a_val_bot = 5
        t_a_top = Text(str(a_val_top), color=BLUE, font_size=48)
        t_a_bot = Text(str(a_val_bot), color=BLUE, font_size=48)
        grp_a_nums = VGroup(t_a_top, t_a_bot).arrange(DOWN, buff=0.8)
        # Brackets for A
        # Use simple vertical bars or large brackets using Text
        br_a_l = Text("[", font_size=100, weight=LIGHT).next_to(grp_a_nums, LEFT, buff=0.1)
        br_a_r = Text("]", font_size=100, weight=LIGHT).next_to(grp_a_nums, RIGHT, buff=0.1)
        # Adjust bracket height/position slightly to center vertically
        br_a_l.shift(UP * 0.05)
        br_a_r.shift(UP * 0.05)
        vec_a = VGroup(br_a_l, grp_a_nums, br_a_r).move_to(LEFT * 4)
        # Vector B (Middle-Left)
        b_val_top = 3
        b_val_bot = 1
        t_b_top = Text(str(b_val_top), color=YELLOW, font_size=48)
        t_b_bot = Text(str(b_val_bot), color=YELLOW, font_size=48)
        grp_b_nums = VGroup(t_b_top, t_b_bot).arrange(DOWN, buff=0.8)
        br_b_l = Text("[", font_size=100, weight=LIGHT).next_to(grp_b_nums, LEFT, buff=0.1)
        br_b_r = Text("]", font_size=100, weight=LIGHT).next_to(grp_b_nums, RIGHT, buff=0.1)
        br_b_l.shift(UP * 0.05)
        br_b_r.shift(UP * 0.05)
        vec_b = VGroup(br_b_l, grp_b_nums, br_b_r).move_to(LEFT * 1)
        # Operator
        plus_sign = Text("+", font_size=60).move_to((vec_a.get_center() + vec_b.get_center()) / 2)
        # Equals
        eq_sign = Text("=", font_size=60).next_to(vec_b, RIGHT, buff=0.5)
        # 2. Animation Sequence
        # Intro: Fade in vectors and plus
        self.play(
            FadeIn(vec_a, shift=UP),
            FadeIn(vec_b, shift=UP),
            Write(plus_sign),
            run_time=1.5
        )
        self.wait(0.5)
        # "Component-wise" visualization (Lines)
        # Create lines connecting top to top, bottom to bottom
        line_top = Line(t_a_top.get_right(), t_b_top.get_left(), color=GREY, stroke_width=2)
        line_bot = Line(t_a_bot.get_right(), t_b_bot.get_left(), color=GREY, stroke_width=2)
        self.play(
            Create(line_top),
            Create(line_bot),
            run_time=1.0
        )
        # Prepare Result Container (Right)
        # We construct the intermediate state: [ 2 + 3 ]
        #                                      [ 5 + 1 ]
        # Top Expression
        res_t_a = t_a_top.copy()
        res_t_plus = Text("+", font_size=36)
        res_t_b = t_b_top.copy()
        res_top_grp = VGroup(res_t_a, res_t_plus, res_t_b).arrange(RIGHT, buff=0.2)
        # Bottom Expression
        res_b_a = t_a_bot.copy()
        res_b_plus = Text("+", font_size=36)
        res_b_b = t_b_bot.copy()
        res_bot_grp = VGroup(res_b_a, res_b_plus, res_b_b).arrange(RIGHT, buff=0.2)
        # Group them vertically
        res_nums_grp = VGroup(res_top_grp, res_bot_grp).arrange(DOWN, buff=0.8)
        res_nums_grp.next_to(eq_sign, RIGHT, buff=0.5)
        # Brackets for Result
        br_res_l = Text("[", font_size=100, weight=LIGHT).next_to(res_nums_grp, LEFT, buff=0.1)
        br_res_r = Text("]", font_size=100, weight=LIGHT).next_to(res_nums_grp, RIGHT, buff=0.1)
        br_res_l.shift(UP * 0.05)
        br_res_r.shift(UP * 0.05)
        res_vec_container = VGroup(br_res_l, br_res_r)
        # Animation: Move numbers to result
        self.play(
            Write(eq_sign),
            FadeIn(res_vec_container),
            FadeOut(line_top),
            FadeOut(line_bot),
            # Move Top components
            TransformFromCopy(t_a_top, res_t_a),
            TransformFromCopy(t_b_top, res_t_b),
            # Move Bottom components
            TransformFromCopy(t_a_bot, res_b_a),
            TransformFromCopy(t_b_bot, res_b_b),
            # Write pluses
            Write(res_t_plus),
            Write(res_b_plus),
            run_time=2.5
        )
        self.wait(0.5)
        # Calculation Phase
        # Transform expressions to final numbers
        final_top = Text(str(a_val_top + b_val_top), color=GREEN, font_size=48)
        final_bot = Text(str(a_val_bot + b_val_bot), color=GREEN, font_size=48)
        # Position final numbers where the expressions were
        final_top.move_to(res_top_grp.get_center())
        final_bot.move_to(res_bot_grp.get_center())
        # We also need to shrink the brackets horizontally slightly as the content shrinks,
        # but for simplicity and smoothness, we will just transform the content.
        # Actually, let's just center them in the existing bracket vertical space.
        # Re-group for clean transform
        final_content = VGroup(final_top, final_bot)
        # To make brackets adjust, we define the final bracket state
        final_grp_spaced = VGroup(final_top, final_bot).arrange(DOWN, buff=0.8)
        final_grp_spaced.move_to(res_nums_grp.get_center())
        final_br_l = Text("[", font_size=100, weight=LIGHT).next_to(final_grp_spaced, LEFT, buff=0.1)
        final_br_r = Text("]", font_size=100, weight=LIGHT).next_to(final_grp_spaced, RIGHT, buff=0.1)
        final_br_l.shift(UP * 0.05)
        final_br_r.shift(UP * 0.05)
        self.play(
            ReplacementTransform(res_top_grp, final_top),
            ReplacementTransform(res_bot_grp, final_bot),
            ReplacementTransform(br_res_l, final_br_l),
            ReplacementTransform(br_res_r, final_br_r),
            run_time=1.5
        )
        # Highlight result
        box = SurroundingRectangle(VGroup(final_br_l, final_br_r, final_top, final_bot), color=GREEN, buff=0.2)
        self.play(Create(box), run_time=1.0)
        self.wait(2)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 10.004
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
