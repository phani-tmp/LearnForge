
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
        # Helper function to create a text-based vector representation
        def create_vector(top_val, bot_val, color):
            # Create numbers
            t_text = Text(str(top_val), font_size=48, color=color)
            b_text = Text(str(bot_val), font_size=48, color=color)
            nums = VGroup(t_text, b_text).arrange(DOWN, buff=0.6)
            # Create brackets using Text (No LaTeX)
            l_bracket = Text("[", font_size=100, font="Arial").scale_to_fit_height(nums.height + 0.5)
            l_bracket.stretch(0.6, 0) # Make it thinner
            r_bracket = Text("]", font_size=100, font="Arial").scale_to_fit_height(nums.height + 0.5)
            r_bracket.stretch(0.6, 0)
            l_bracket.next_to(nums, LEFT, buff=0.1)
            r_bracket.next_to(nums, RIGHT, buff=0.1)
            return VGroup(l_bracket, nums, r_bracket), t_text, b_text
        # 1. Setup Objects
        # Vector A [2, 5]
        vec_a, a_top, a_bot = create_vector(2, 5, BLUE)
        vec_a.move_to(LEFT * 4)
        # Operator
        plus_sign = Text("+", font_size=60).next_to(vec_a, RIGHT, buff=0.5)
        # Vector B [3, 1]
        vec_b, b_top, b_bot = create_vector(3, 1, TEAL)
        vec_b.next_to(plus_sign, RIGHT, buff=0.5)
        # Equals
        eq_sign = Text("=", font_size=60).next_to(vec_b, RIGHT, buff=0.5)
        # Result Container (Empty initially)
        # We will build the result visualization manually
        res_l_bracket = Text("[", font_size=100, font="Arial").scale_to_fit_height(vec_a.height)
        res_l_bracket.stretch(0.6, 0)
        res_r_bracket = Text("]", font_size=100, font="Arial").scale_to_fit_height(vec_a.height)
        res_r_bracket.stretch(0.6, 0)
        res_group = VGroup(res_l_bracket, res_r_bracket).next_to(eq_sign, RIGHT, buff=0.5)
        res_r_bracket.shift(RIGHT * 1.5) # Make space for calculation
        # 2. Animation Sequence
        # Intro: Show the equation setup
        self.play(
            FadeIn(vec_a, shift=UP),
            FadeIn(plus_sign),
            FadeIn(vec_b, shift=UP),
            FadeIn(eq_sign),
            FadeIn(res_group),
            run_time=2
        )
        self.wait(0.5)
        # --- COMPONENT 0 (UP) ---
        # Highlight top components
        rect_a = SurroundingRectangle(a_top, color=YELLOW, buff=0.1)
        rect_b = SurroundingRectangle(b_top, color=YELLOW, buff=0.1)
        self.play(
            Create(rect_a),
            Create(rect_b),
            run_time=1
        )
        # Move copies to result area
        a_copy = a_top.copy()
        b_copy = b_top.copy()
        plus_copy = plus_sign.copy().scale(0.7)
        # Target position for calculation
        calc_center_top = res_group.get_center() + UP * 0.45
        self.play(
            a_copy.animate.move_to(calc_center_top + LEFT * 0.5),
            b_copy.animate.move_to(calc_center_top + RIGHT * 0.5),
            FadeIn(plus_copy, target_position=calc_center_top),
            run_time=1.5
        )
        # Transform 2 + 3 -> 5
        sum_top = Text("5", font_size=48, color=GREEN).move_to(calc_center_top)
        temp_group_top = VGroup(a_copy, plus_copy, b_copy)
        self.play(
            ReplacementTransform(temp_group_top, sum_top),
            FadeOut(rect_a),
            FadeOut(rect_b),
            run_time=1
        )
        self.wait(0.5)
        # --- COMPONENT 1 (DOWN) ---
        # Highlight bottom components
        rect_a_bot = SurroundingRectangle(a_bot, color=YELLOW, buff=0.1)
        rect_b_bot = SurroundingRectangle(b_bot, color=YELLOW, buff=0.1)
        self.play(
            Create(rect_a_bot),
            Create(rect_b_bot),
            run_time=1
        )
        # Move copies
        a_bot_copy = a_bot.copy()
        b_bot_copy = b_bot.copy()
        plus_bot_copy = plus_sign.copy().scale(0.7)
        calc_center_bot = res_group.get_center() + DOWN * 0.45
        self.play(
            a_bot_copy.animate.move_to(calc_center_bot + LEFT * 0.5),
            b_bot_copy.animate.move_to(calc_center_bot + RIGHT * 0.5),
            FadeIn(plus_bot_copy, target_position=calc_center_bot),
            run_time=1.5
        )
        # Transform 5 + 1 -> 6
        sum_bot = Text("6", font_size=48, color=GREEN).move_to(calc_center_bot)
        temp_group_bot = VGroup(a_bot_copy, plus_bot_copy, b_bot_copy)
        self.play(
            ReplacementTransform(temp_group_bot, sum_bot),
            FadeOut(rect_a_bot),
            FadeOut(rect_b_bot),
            run_time=1
        )
        # Final cleanup: tighten the result brackets
        # Currently brackets are wide to hold "2 + 3". Now we shrink them to fit "5"
        final_res_vec = VGroup(res_l_bracket, sum_top, sum_bot, res_r_bracket)
        target_l = res_l_bracket.copy().next_to(VGroup(sum_top, sum_bot), LEFT, buff=0.1)
        target_r = res_r_bracket.copy().next_to(VGroup(sum_top, sum_bot), RIGHT, buff=0.1)
        self.play(
            Transform(res_l_bracket, target_l),
            Transform(res_r_bracket, target_r),
            run_time=1.5
        )
        self.wait(1)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 12.284
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
