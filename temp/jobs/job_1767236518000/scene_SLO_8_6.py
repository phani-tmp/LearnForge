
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
                # Scene 8: Introduction to Salts - Part 6
        # Focus: Neutral Salts (NaCl) and Litmus Test
        # 1. Setup Objects
        # Beaker/Jar Geometry
        beaker_width = 3.0
        beaker_height = 3.5
        beaker_glass = VGroup(
            Line(UL * beaker_width/2 + UP * beaker_height/2, DL * beaker_width/2 + DOWN * beaker_height/2),
            Line(DL * beaker_width/2 + DOWN * beaker_height/2, DR * beaker_width/2 + DOWN * beaker_height/2),
            Line(DR * beaker_width/2 + DOWN * beaker_height/2, UR * beaker_width/2 + UP * beaker_height/2)
        ).set_stroke(WHITE, 4)
        # Solution (NaCl)
        solution_level = Rectangle(
            width=beaker_width - 0.1,
            height=2.0
        ).set_fill(BLUE_A, opacity=0.4).set_stroke(width=0)
        solution_level.move_to(beaker_glass.get_bottom() + UP * 1.0)
        # Label
        label_text = MathTex(r"\text{Neutral Salt (NaCl)}")
        label_text.next_to(beaker_glass, DOWN, buff=0.5)
        # Grouping the Jar setup
        jar_group = VGroup(beaker_glass, solution_level, label_text)
        jar_group.move_to(ORIGIN)
        # Litmus Papers
        # Red Litmus
        red_strip = Rectangle(width=0.4, height=2.5).set_fill(RED, opacity=1).set_stroke(WHITE, 1)
        red_strip.move_to(jar_group.get_top() + LEFT * 0.8 + UP * 1.5)
        # Blue Litmus
        blue_strip = Rectangle(width=0.4, height=2.5).set_fill(BLUE, opacity=1).set_stroke(WHITE, 1)
        blue_strip.move_to(jar_group.get_top() + RIGHT * 0.8 + UP * 1.5)
        # Labels for strips (initially)
        red_label = MathTex(r"\text{Red}").scale(0.6).next_to(red_strip, UP)
        blue_label = MathTex(r"\text{Blue}").scale(0.6).next_to(blue_strip, UP)
        litmus_group = VGroup(red_strip, blue_strip, red_label, blue_label)
        # 2. Animation Sequence
        # Step 1: Intro / Zoom in on Jar (approx 3s)
        # We simulate a zoom by creating it small then scaling up, or just creating it.
        # Given the style, a smooth Create is best.
        self.play(
            Create(beaker_glass),
            FadeIn(solution_level),
            Write(label_text),
            run_time=2.5,
            rate_func=smooth
        )
        # Step 2: Introduce Litmus Papers (approx 2s)
        self.play(
            FadeIn(litmus_group),
            run_time=1.5,
            rate_func=smooth
        )
        # Step 3: Dip the papers (approx 3s)
        # Move them down into the solution
        dip_distance = DOWN * 2.2
        self.play(
            red_strip.animate.shift(dip_distance),
            blue_strip.animate.shift(dip_distance),
            red_label.animate.shift(dip_distance),
            blue_label.animate.shift(dip_distance),
            run_time=2.5,
            rate_func=linear
        )
        # Step 4: Observation - No Change (approx 3s)
        # Highlight that colors remain the same
        no_change_text = MathTex(r"\text{No Color Change}")
        no_change_text.move_to(UP * 2.5) # Position above the jar
        # Create arrows pointing to the submerged part
        arrow_red = Arrow(start=red_strip.get_right() + DOWN*0.5, end=red_strip.get_center() + DOWN*0.5, color=WHITE).scale(0.5)
        arrow_blue = Arrow(start=blue_strip.get_left() + DOWN*0.5, end=blue_strip.get_center() + DOWN*0.5, color=WHITE).scale(0.5)
        self.play(
            Write(no_change_text),
            FadeIn(arrow_red),
            FadeIn(arrow_blue),
            run_time=2.0
        )
        self.wait(1.0)
        # Step 5: Conclusion - Neutral Checkmark (approx 4.2s to fill time)
        # Green checkmark
        check_mark = MathTex(r"\checkmark").scale(3).set_color(GREEN)
        check_mark.move_to(ORIGIN)
        neutral_result = MathTex(r"\text{Neutral}").set_color(GREEN).scale(1.5)
        neutral_result.next_to(check_mark, DOWN)
        # Fade out arrows and old text to make room for result overlay
        self.play(
            FadeOut(arrow_red),
            FadeOut(arrow_blue),
            FadeOut(no_change_text),
            jar_group.animate.set_opacity(0.3), # Dim the background slightly
            litmus_group.animate.set_opacity(0.3),
            run_time=1.5
        )
        self.play(
            GrowFromCenter(check_mark),
            Write(neutral_result),
            run_time=1.5,
            rate_func=smooth
        )
        self.wait(1.228) # Padding to hit exact timing
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 14.228
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
