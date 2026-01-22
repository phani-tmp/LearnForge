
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
        # Helper function to create vector visuals with manual brackets
        def create_vector(values, color=WHITE, num_opacity=1):
            # Create number text objects
            nums = VGroup(*[Text(str(v), font_size=40, color=color) for v in values])
            nums.arrange(DOWN, buff=0.6)
            nums.set_opacity(num_opacity)
            # Dimensions for brackets
            h = nums.height + 0.5
            w = 0.15
            # Left Bracket geometry
            lb_p1 = nums.get_center() + UP * h/2 + LEFT * (nums.width/2 + 0.2) + RIGHT * w
            lb_p2 = nums.get_center() + UP * h/2 + LEFT * (nums.width/2 + 0.2)
            lb_p3 = nums.get_center() + DOWN * h/2 + LEFT * (nums.width/2 + 0.2)
            lb_p4 = nums.get_center() + DOWN * h/2 + LEFT * (nums.width/2 + 0.2) + RIGHT * w
            lb = VGroup(
                Line(lb_p1, lb_p2),
                Line(lb_p2, lb_p3),
                Line(lb_p3, lb_p4)
            ).set_stroke(WHITE, 3)
            # Right Bracket geometry
            rb_p1 = nums.get_center() + UP * h/2 + RIGHT * (nums.width/2 + 0.2) + LEFT * w
            rb_p2 = nums.get_center() + UP * h/2 + RIGHT * (nums.width/2 + 0.2)
            rb_p3 = nums.get_center() + DOWN * h/2 + RIGHT * (nums.width/2 + 0.2)
            rb_p4 = nums.get_center() + DOWN * h/2 + RIGHT * (nums.width/2 + 0.2) + LEFT * w
            rb = VGroup(
                Line(rb_p1, rb_p2),
                Line(rb_p2, rb_p3),
                Line(rb_p3, rb_p4)
            ).set_stroke(WHITE, 3)
            return VGroup(lb, nums, rb)
        # 1. Setup Data
        vals_a = [5, 8]
        vals_b = [2, 3]
        vals_res = [3, 5]
        # 2. Create Mobjects
        vec_a = create_vector(vals_a, color=BLUE)
        vec_b = create_vector(vals_b, color=YELLOW)
        vec_res = create_vector(vals_res, color=GREEN, num_opacity=0) # Numbers hidden initially
        minus_sign = Text("-", font_size=60)
        equals_sign = Text("=", font_size=60)
        # 3. Layout
        equation_group = VGroup(vec_a, minus_sign, vec_b, equals_sign, vec_res)
        equation_group.arrange(RIGHT, buff=0.5)
        # 4. Animation Sequence
        # Intro: Show the equation setup (approx 2s)
        self.play(
            Write(vec_a),
            Write(minus_sign),
            Write(vec_b),
            Write(equals_sign),
            Write(vec_res[0]), # Left bracket
            Write(vec_res[2]), # Right bracket
            run_time=2
        )
        self.wait(0.5)
        # Operation 1: Top Row (approx 3.5s)
        # Highlight top elements
        top_a = vec_a[1][0]
        top_b = vec_b[1][0]
        top_res = vec_res[1][0]
        hl_box_1 = SurroundingRectangle(top_a, color=BLUE, buff=0.15)
        hl_box_2 = SurroundingRectangle(top_b, color=YELLOW, buff=0.15)
        self.play(Create(hl_box_1), Create(hl_box_2), run_time=0.5)
        # Show arithmetic helper
        arithmetic_1 = Text("5 - 2 = 3", font_size=32, color=GREEN)
        arithmetic_1.next_to(equation_group, UP, buff=1.0)
        self.play(Write(arithmetic_1), run_time=1)
        # Transform result into vector
        self.play(
            Transform(arithmetic_1.copy(), top_res),
            top_res.animate.set_opacity(1),
            FadeOut(hl_box_1), 
            FadeOut(hl_box_2),
            run_time=1.5
        )
        self.play(FadeOut(arithmetic_1), run_time=0.5)
        # Operation 2: Bottom Row (approx 3.5s)
        # Highlight bottom elements
        bot_a = vec_a[1][1]
        bot_b = vec_b[1][1]
        bot_res = vec_res[1][1]
        hl_box_3 = SurroundingRectangle(bot_a, color=BLUE, buff=0.15)
        hl_box_4 = SurroundingRectangle(bot_b, color=YELLOW, buff=0.15)
        self.play(Create(hl_box_3), Create(hl_box_4), run_time=0.5)
        # Show arithmetic helper
        arithmetic_2 = Text("8 - 3 = 5", font_size=32, color=GREEN)
        arithmetic_2.next_to(equation_group, UP, buff=1.0)
        self.play(Write(arithmetic_2), run_time=1)
        # Transform result into vector
        self.play(
            Transform(arithmetic_2.copy(), bot_res),
            bot_res.animate.set_opacity(1),
            FadeOut(hl_box_3), 
            FadeOut(hl_box_4),
            run_time=1.5
        )
        self.play(FadeOut(arithmetic_2), run_time=0.5)
        # Final hold to fill time
        self.wait(0.84)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 10.34
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
