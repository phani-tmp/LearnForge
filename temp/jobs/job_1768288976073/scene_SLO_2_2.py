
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
                # Inner logic only, no class definitions
        # Scene: Testing with Indicators: Turmeric and Litmus Paper - Part 2
        # Time: ~14.612s
        # 1. SETUP & BACKGROUND
        # ----------------------------------------
        # Split screen line (optional, but helps visual separation)
        separator = Line(UP * 4, DOWN * 4, color=GREY, stroke_width=2)
        # 2. LEFT SIDE: ACID (LEMON JUICE)
        # ----------------------------------------
        # Beaker Construction
        beaker_l_lines = VGroup(
            Line(start=LEFT + UP, end=LEFT + DOWN, color=WHITE),      # Left wall
            Line(start=LEFT + DOWN, end=RIGHT + DOWN, color=WHITE),   # Bottom
            Line(start=RIGHT + DOWN, end=RIGHT + UP, color=WHITE)     # Right wall
        ).scale(1.2).shift(LEFT * 3.5 + DOWN * 0.5)
        # Liquid (Lemon Juice - Yellow)
        liquid_l = Rectangle(
            width=2.4, height=1.8, 
            color=YELLOW, fill_opacity=0.6, stroke_width=0
        ).move_to(beaker_l_lines.get_bottom() + UP * 0.9)
        # Labels
        label_l_substance = Tex(r"Lemon Juice").next_to(beaker_l_lines, DOWN)
        label_l_result = Tex(r"\textbf{ACID}", color=RED).scale(1.5).next_to(beaker_l_lines, UP, buff=1.5)
        # Blue Litmus Strip (Constructed of two parts: Handle and Reactive Tip)
        strip_l_handle = Rectangle(width=0.4, height=1.5, color=BLUE, fill_opacity=1, stroke_width=1)
        strip_l_tip = Rectangle(width=0.4, height=1.0, color=BLUE, fill_opacity=1, stroke_width=1)
        strip_l_tip.next_to(strip_l_handle, DOWN, buff=0)
        strip_l = VGroup(strip_l_handle, strip_l_tip).move_to(beaker_l_lines.get_top() + UP * 2)
        # Grouping Left Elements
        group_left = VGroup(beaker_l_lines, liquid_l, label_l_substance)
        # 3. RIGHT SIDE: BASE (SOAP WATER)
        # ----------------------------------------
        # Beaker Construction
        beaker_r_lines = VGroup(
            Line(start=LEFT + UP, end=LEFT + DOWN, color=WHITE),
            Line(start=LEFT + DOWN, end=RIGHT + DOWN, color=WHITE),
            Line(start=RIGHT + DOWN, end=RIGHT + UP, color=WHITE)
        ).scale(1.2).shift(RIGHT * 3.5 + DOWN * 0.5)
        # Liquid (Soap Water - Teal/Greyish)
        liquid_r = Rectangle(
            width=2.4, height=1.8, 
            color=TEAL, fill_opacity=0.5, stroke_width=0
        ).move_to(beaker_r_lines.get_bottom() + UP * 0.9)
        # Labels
        label_r_substance = Tex(r"Soap Water").next_to(beaker_r_lines, DOWN)
        label_r_result = Tex(r"\textbf{BASE}", color=BLUE).scale(1.5).next_to(beaker_r_lines, UP, buff=1.5)
        # Red Litmus Strip
        strip_r_handle = Rectangle(width=0.4, height=1.5, color=RED, fill_opacity=1, stroke_width=1)
        strip_r_tip = Rectangle(width=0.4, height=1.0, color=RED, fill_opacity=1, stroke_width=1)
        strip_r_tip.next_to(strip_r_handle, DOWN, buff=0)
        strip_r = VGroup(strip_r_handle, strip_r_tip).move_to(beaker_r_lines.get_top() + UP * 2)
        # Grouping Right Elements
        group_right = VGroup(beaker_r_lines, liquid_r, label_r_substance)
        # 4. ANIMATION SEQUENCE
        # ----------------------------------------
        # Intro: Show Beakers (0s - 2s)
        self.play(
            FadeIn(group_left),
            FadeIn(group_right),
            Create(separator),
            run_time=1.5,
            rate_func=smooth
        )
        # Action 1: Blue Litmus into Acid (2s - 7s)
        # Bring strip in
        self.play(FadeIn(strip_l, shift=DOWN), run_time=1)
        # Dip
        self.play(
            strip_l.animate.shift(DOWN * 1.8),
            run_time=1.5,
            rate_func=smooth
        )
        # Color Change (Blue -> Red) & Text
        self.play(
            strip_l_tip.animate.set_color(RED),
            run_time=1
        )
        self.play(
            Write(label_l_result),
            run_time=1
        )
        # Action 2: Red Litmus into Base (7s - 12s)
        # Bring strip in
        self.play(FadeIn(strip_r, shift=DOWN), run_time=1)
        # Dip
        self.play(
            strip_r.animate.shift(DOWN * 1.8),
            run_time=1.5,
            rate_func=smooth
        )
        # Color Change (Red -> Blue) & Text
        self.play(
            strip_r_tip.animate.set_color(BLUE),
            run_time=1
        )
        self.play(
            Write(label_r_result),
            run_time=1
        )
        # Conclusion / Hold (12s - 14.6s)
        # Highlight the results
        box_l = SurroundingRectangle(label_l_result, color=RED, buff=0.2)
        box_r = SurroundingRectangle(label_r_result, color=BLUE, buff=0.2)
        self.play(
            Create(box_l),
            Create(box_r),
            run_time=1.0
        )
        self.wait(1.6) # Fill remaining time to ~14.6s
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 14.612
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
