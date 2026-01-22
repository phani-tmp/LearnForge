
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
        # Define colors and styles
        c_v = BLUE
        c_w = GREEN
        c_text = WHITE
        c_highlight = YELLOW
        # 1. Setup: Display initial vector elements
        # We start with the components separated, representing the input data
        t_v1 = Text("v₁", color=c_v, font_size=60)
        t_w1 = Text("w₁", color=c_w, font_size=60)
        t_v2 = Text("v₂", color=c_v, font_size=60)
        t_w2 = Text("w₂", color=c_w, font_size=60)
        # Group them into pairs (columns)
        pair_1 = VGroup(t_v1, t_w1).arrange(DOWN, buff=1.0).shift(LEFT * 3)
        pair_2 = VGroup(t_v2, t_w2).arrange(DOWN, buff=1.0).shift(RIGHT * 3)
        self.play(FadeIn(pair_1), FadeIn(pair_2), run_time=1.0)
        # 2. Subtract: "subtract the corresponding elements"
        # Define helper to create the difference group: (v - w)
        def create_diff_group(v_mob, w_mob):
            lp = Text("(", color=c_text, font_size=60)
            # Create new text objects for destination to ensure clean transform
            v_new = Text(v_mob.text, color=v_mob.color, font_size=60)
            minus = Text("-", color=c_text, font_size=60)
            w_new = Text(w_mob.text, color=w_mob.color, font_size=60)
            rp = Text(")", color=c_text, font_size=60)
            return VGroup(lp, v_new, minus, w_new, rp).arrange(RIGHT, buff=0.15)
        # Create target groups at the same locations
        diff_1 = create_diff_group(t_v1, t_w1).move_to(pair_1.get_center())
        diff_2 = create_diff_group(t_v2, t_w2).move_to(pair_2.get_center())
        self.play(
            ReplacementTransform(pair_1, diff_1),
            ReplacementTransform(pair_2, diff_2),
            run_time=2.5
        )
        # 3. Square: "square those differences"
        # Create squared symbols
        sq_1 = Text("²", color=c_text, font_size=40).next_to(diff_1, UR, buff=0.05).shift(DOWN * 0.25)
        sq_2 = Text("²", color=c_text, font_size=40).next_to(diff_2, UR, buff=0.05).shift(DOWN * 0.25)
        self.play(Write(sq_1), Write(sq_2), run_time=1.5)
        # Group terms with their exponents for the next movement
        term_1 = VGroup(diff_1, sq_1)
        term_2 = VGroup(diff_2, sq_2)
        # 4. Sum: "sum them up"
        plus_sign = Text("+", color=c_text, font_size=60)
        # Calculate target positions for the equation: term1 + term2
        # We use a temporary group to calculate positions, then animate to them
        target_equation = VGroup(term_1.copy(), plus_sign, term_2.copy()).arrange(RIGHT, buff=0.5).move_to(ORIGIN)
        self.play(
            term_1.animate.move_to(target_equation[0].get_center()),
            FadeIn(plus_sign, shift=UP*0.5), # Fade in plus sign at center
            term_2.animate.move_to(target_equation[2].get_center()),
            # Ensure plus sign ends up exactly where arranged
            plus_sign.animate.move_to(target_equation[1].get_center()), 
            run_time=2.0
        )
        # Group the current equation state
        equation_body = VGroup(term_1, plus_sign, term_2)
        # 5. Sqrt: "and take the square root"
        # Create radical symbol and bar
        radical = Text("√", font_size=90, color=c_text)
        radical.next_to(equation_body, LEFT, buff=0.1).shift(UP * 0.15)
        # Create the horizontal bar over the equation
        # Get exact coordinates
        bar_y = equation_body.get_top()[1] + 0.2
        bar_start = [radical.get_right()[0] - 0.2, bar_y, 0] # Slightly overlap with radical
        bar_end = [equation_body.get_right()[0], bar_y, 0]
        radical_bar = Line(bar_start, bar_end, color=c_text, stroke_width=4)
        # Label
        label = Text("Distance =", color=c_highlight, font_size=50)
        label.next_to(radical, LEFT, buff=0.3)
        # Create a final group to center the whole expression on screen
        final_assembly = VGroup(label, radical, radical_bar, equation_body)
        center_shift = ORIGIN - final_assembly.get_center()
        self.play(
            Write(radical),
            Create(radical_bar),
            Write(label),
            # Shift existing elements to maintain center balance
            equation_body.animate.shift(center_shift),
            radical.animate.shift(center_shift),
            radical_bar.animate.shift(center_shift),
            label.animate.shift(center_shift),
            run_time=3.0
        )
        # Hold for narration and final visual absorption
        self.wait(3.148)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 13.148
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
