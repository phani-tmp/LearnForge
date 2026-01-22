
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
                # Scene Setup
        divider = Line(UP * 3.5, DOWN * 3.5).set_color(GREY)
        # --- LEFT SIDE (ACID) ---
        # Beaker representation
        beaker_l_outline = VGroup(
            Line(UL + LEFT*2, DL + LEFT*2),
            Line(DL + LEFT*2, DR + LEFT*2),
            Line(DR + LEFT*2, UR + LEFT*2)
        ).set_stroke(WHITE, 4)
        beaker_l_outline.shift(LEFT * 3 + DOWN * 0.5)
        # Lemon Juice Liquid
        liquid_l = Rectangle(width=2, height=1.5).set_fill(YELLOW, opacity=0.6).set_stroke(width=0)
        liquid_l.move_to(beaker_l_outline.get_bottom() + UP * 0.75)
        # Label
        label_acid = MathTex(r"\text{Lemon Juice (Acid)}").scale(0.7).next_to(beaker_l_outline, UP)
        # Blue Litmus Strip (Split into top and bottom for color change logic)
        strip_l_top = Rectangle(width=0.4, height=1.0).set_fill(BLUE, opacity=1).set_stroke(WHITE, 1)
        strip_l_bottom = Rectangle(width=0.4, height=1.0).set_fill(BLUE, opacity=1).set_stroke(WHITE, 1)
        strip_l = VGroup(strip_l_top, strip_l_bottom).arrange(DOWN, buff=0)
        strip_l.move_to(beaker_l_outline.get_top() + UP * 1.5)
        # --- RIGHT SIDE (BASE) ---
        # Beaker representation
        beaker_r_outline = beaker_l_outline.copy().move_to(RIGHT * 3 + DOWN * 0.5)
        # Soap Water Liquid
        liquid_r = Rectangle(width=2, height=1.5).set_fill(GREY_B, opacity=0.6).set_stroke(width=0)
        liquid_r.move_to(beaker_r_outline.get_bottom() + UP * 0.75)
        # Label
        label_base = MathTex(r"\text{Soap Water (Base)}").scale(0.7).next_to(beaker_r_outline, UP)
        # Red Litmus Strip
        strip_r_top = Rectangle(width=0.4, height=1.0).set_fill(RED, opacity=1).set_stroke(WHITE, 1)
        strip_r_bottom = Rectangle(width=0.4, height=1.0).set_fill(RED, opacity=1).set_stroke(WHITE, 1)
        strip_r = VGroup(strip_r_top, strip_r_bottom).arrange(DOWN, buff=0)
        strip_r.move_to(beaker_r_outline.get_top() + UP * 1.5)
        # --- STUDENT ---
        # Simple geometric student face
        face = Circle(radius=0.8, color=WHITE).set_fill(BLACK, opacity=1)
        eye_l = Circle(radius=0.08, color=WHITE).set_fill(WHITE, 1).move_to(face.get_center() + UL * 0.3)
        eye_r = Circle(radius=0.08, color=WHITE).set_fill(WHITE, 1).move_to(face.get_center() + UR * 0.3)
        smile = Arc(radius=0.5, start_angle=PI + PI/6, angle=PI - PI/3, color=WHITE).move_to(face.get_center() + DOWN * 0.1)
        student = VGroup(face, eye_l, eye_r, smile).move_to(UP * 2.5)
        # --- ANIMATION SEQUENCE ---
        # 1. Setup Scene (3s)
        self.play(
            Create(divider),
            Create(beaker_l_outline),
            FadeIn(liquid_l),
            Write(label_acid),
            Create(beaker_r_outline),
            FadeIn(liquid_r),
            Write(label_base),
            run_time=2,
            rate_func=smooth
        )
        self.play(
            FadeIn(strip_l),
            FadeIn(strip_r),
            run_time=1
        )
        # 2. Dipping Process (5s)
        # Move strips down into liquid
        self.play(
            strip_l.animate.shift(DOWN * 1.8),
            strip_r.animate.shift(DOWN * 1.8),
            run_time=1.5,
            rate_func=linear
        )
        # Change colors of the bottom halves
        # Blue -> Red (Acid) | Red -> Blue (Base)
        self.play(
            strip_l_bottom.animate.set_fill(RED),
            strip_r_bottom.animate.set_fill(BLUE),
            run_time=1.5,
            rate_func=smooth
        )
        # Move strips up
        self.play(
            strip_l.animate.shift(UP * 1.8),
            strip_r.animate.shift(UP * 1.8),
            run_time=1.5,
            rate_func=linear
        )
        # 3. Mnemonics and Student (8s)
        # Clear liquids and beakers to make room
        self.play(
            FadeOut(beaker_l_outline), FadeOut(liquid_l), FadeOut(label_acid),
            FadeOut(beaker_r_outline), FadeOut(liquid_r), FadeOut(label_base),
            FadeOut(divider),
            run_time=1
        )
        # Bring in Student
        self.play(FadeIn(student), run_time=1)
        # Move strips to student's "hands" (sides of face)
        self.play(
            strip_l.animate.scale(0.8).next_to(student, LEFT, buff=0.5),
            strip_r.animate.scale(0.8).next_to(student, RIGHT, buff=0.5),
            run_time=1.5,
            rate_func=smooth
        )
        # Write Mnemonics
        text_acid = MathTex(r"\text{Blue Litmus} \to \text{Red} \implies \text{Acid}", color=RED)
        text_base = MathTex(r"\text{Red Litmus} \to \text{Blue} \implies \text{Base}", color=BLUE)
        text_group = VGroup(text_acid, text_base).arrange(DOWN, buff=0.5).next_to(student, DOWN, buff=1)
        self.play(Write(text_acid), run_time=2)
        self.play(Write(text_base), run_time=2)
        self.wait(2)
        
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
