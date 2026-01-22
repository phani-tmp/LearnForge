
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
        # Create a helper function to build a beaker with water
        def create_beaker(position):
            # Glass container (U-shape)
            glass_outline = Polyline(
                [UL * 0.8 + LEFT * 0.5, DL * 0.8 + LEFT * 0.5, DR * 0.8 + RIGHT * 0.5, UR * 0.8 + RIGHT * 0.5],
                color=WHITE,
                stroke_width=4
            )
            # Water liquid
            water = Rectangle(
                width=1.8,
                height=1.4,
                fill_color=BLUE_A,
                fill_opacity=0.4,
                stroke_width=0
            ).move_to(glass_outline.get_bottom() + UP * 0.7)
            # Label
            label = MathTex(r"\text{H}_2\text{O}", color=BLUE_B).scale(0.8)
            label.move_to(water.get_center())
            beaker_group = VGroup(water, glass_outline, label).move_to(position)
            return beaker_group
        # Create two beakers for the split screen effect
        left_beaker = create_beaker(LEFT * 3.5 + DOWN * 1)
        right_beaker = create_beaker(RIGHT * 3.5 + DOWN * 1)
        # Create Litmus Papers
        # Blue Litmus (Left side)
        blue_strip = Rectangle(width=0.4, height=2.5, fill_color=BLUE, fill_opacity=1, stroke_color=WHITE, stroke_width=1)
        blue_strip.move_to(left_beaker.get_top() + UP * 1.5)
        blue_label = MathTex(r"\text{Blue}", color=BLUE).scale(0.6).next_to(blue_strip, UP)
        blue_group = VGroup(blue_strip, blue_label)
        # Red Litmus (Right side)
        red_strip = Rectangle(width=0.4, height=2.5, fill_color=RED, fill_opacity=1, stroke_color=WHITE, stroke_width=1)
        red_strip.move_to(right_beaker.get_top() + UP * 1.5)
        red_label = MathTex(r"\text{Red}", color=RED).scale(0.6).next_to(red_strip, UP)
        red_group = VGroup(red_strip, red_label)
        # Cross Mark (No Change)
        cross_line1 = Line(UL, DR, color=GREY).scale(0.5)
        cross_line2 = Line(UR, DL, color=GREY).scale(0.5)
        cross_mark = VGroup(cross_line1, cross_line2).scale(1.5)
        no_change_text = MathTex(r"\text{No Color Change}", color=GREY_A).scale(0.8)
        no_change_group = VGroup(cross_mark, no_change_text).arrange(DOWN, buff=0.2)
        no_change_group.move_to(UP * 0.5) # ORIGIN screen
        # Final Definition Text
        neutral_text = MathTex(r"\text{Neutral (Thatastha)}", color=YELLOW).scale(1.2)
        neutral_text.move_to(UP * 2.5)
        # 2. Animation Sequence (Total approx 17.66s)
        # Part 1: Intro Water (approx 3s)
        # Narration: "Mari Manchi neeru (Water) sangathi enti?"
        self.play(
            Create(left_beaker),
            Create(right_beaker),
            run_time=2,
            rate_func=smooth
        )
        self.wait(1)
        # Part 2: Introduce Strips (approx 2s)
        # Narration: "Deenilo Blue litmus pettina, Red litmus pettina..."
        self.play(
            FadeIn(blue_group, shift=DOWN),
            FadeIn(red_group, shift=DOWN),
            run_time=2,
            rate_func=smooth
        )
        # Part 3: Dipping Action (approx 4s)
        # Narration: "...rangu maradhu!"
        # Dip down
        self.play(
            blue_strip.animate.shift(DOWN * 1.8),
            red_strip.animate.shift(DOWN * 1.8),
            run_time=1.5,
            rate_func=linear
        )
        self.wait(1)
        # Pull up (No color change logic required as colors stay same)
        self.play(
            blue_strip.animate.shift(UP * 1.8),
            red_strip.animate.shift(UP * 1.8),
            run_time=1.5,
            rate_func=linear
        )
        # Part 4: No Change Indication (approx 4s)
        # Narration: "Rendu litmus papers okela untayi."
        self.play(
            Create(cross_mark),
            run_time=1,
            rate_func=smooth
        )
        self.play(
            Write(no_change_text),
            run_time=1.5,
            rate_func=smooth
        )
        self.wait(1.5)
        # Part 5: Conclusion (approx 4.66s)
        # Narration: "Ila rangu marani padarthalanu 'Neutrals' (Thatastha padarthalu) antaru."
        # Clear the ORIGIN slightly to make room or overlay
        self.play(
            FadeOut(no_change_group),
            Transform(VGroup(left_beaker, right_beaker), VGroup(left_beaker, right_beaker).copy().set_opacity(0.5)),
            Write(neutral_text),
            run_time=2,
            rate_func=smooth
        )
        # Highlight the neutral concept
        box = SurroundingRectangle(neutral_text, color=YELLOW, buff=0.2)
        self.play(
            Create(box),
            run_time=1,
            rate_func=smooth
        )
        self.wait(1.66) # Fill remaining time to hit ~17.66s
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 17.66
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
