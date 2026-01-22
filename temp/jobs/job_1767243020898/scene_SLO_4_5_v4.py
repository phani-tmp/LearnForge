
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
                # 1. SETUP OBJECTS
                # ----------------
                # Beaker with Methyl Orange
                # Fixed NameError: UGroup -> VGroup
                beaker_outline = VGroup(
                    Line(UL, DL), Line(DL, DR), Line(DR, UR)
                ).set_color(WHITE).set_stroke(width=4)
                beaker_outline.scale(0.8).shift(2 * LEFT + 0.5 * DOWN)
                liquid = Rectangle(width=beaker_outline.width * 0.9, height=1.5)
                liquid.set_fill(GOLD, opacity=0.8).set_stroke(width=0)
                liquid.move_to(beaker_outline.get_bottom() + UP * 0.75)
                methyl_label = MathTex(r"\text{Methyl Orange}").scale(0.6).next_to(beaker_outline, DOWN)
                beaker_group = VGroup(beaker_outline, liquid, methyl_label)
                # Knife
                handle = Rectangle(width=0.4, height=1.5, color=GREY_D, fill_opacity=1)
                blade = Polygon(
                    handle.get_corner(DL), handle.get_corner(DR), 
                    handle.get_corner(DR) + DOWN * 2.5, handle.get_corner(DL) + DOWN * 2.5 + LEFT * 0.2
                ).set_fill(GREY_A, opacity=0.8).set_stroke(GREY, width=1)
                blade.next_to(handle, DOWN, buff=0)
                knife = VGroup(handle, blade).move_to(UP * 2 + 2 * LEFT)
                # Lemon
                lemon_body = Ellipse(width=2, height=2.5, color=YELLOW, fill_opacity=1)
                lemon_top = Ellipse(width=0.5, height=0.3, color=YELLOW_D, fill_opacity=1).move_to(lemon_body.get_top())
                lemon = VGroup(lemon_body, lemon_top).move_to(2 * RIGHT + 0.5 * DOWN)
                # Reaction Splash (The "Blood")
                blood_splash = Circle(radius=0.4, color=RED, fill_opacity=0.9).move_to(lemon.get_center())
                blood_splash.set_stroke(width=0)
                # Equation
                equation = MathTex(
                    r"\text{Citric Acid}", r" + ", r"\text{Methyl Orange}", r" \rightarrow ", r"\text{Red Color}"
                ).scale(0.8)
                equation.set_color_by_tex("Citric", YELLOW)
                equation.set_color_by_tex("Methyl", GOLD)
                equation.set_color_by_tex("Red", RED)
                equation.to_edge(UP)
                # Conclusion Elements
                final_text = MathTex(r"\text{Science, Not Magic!}").scale(1.2).set_color(TEAL)
                # Geometric Smiley (Student)
                face = Circle(radius=1, color=WHITE)
                left_eye = Circle(radius=0.1, color=WHITE, fill_opacity=1).move_to(face.get_center() + UL * 0.4)
                right_eye = Circle(radius=0.1, color=WHITE, fill_opacity=1).move_to(face.get_center() + UR * 0.4)
                smile = Arc(radius=0.6, start_angle=PI + PI/6, angle=2*PI/3, color=WHITE).move_to(face.get_center() + DOWN * 0.1)
                student = VGroup(face, left_eye, right_eye, smile).next_to(final_text, DOWN)
                conclusion_group = VGroup(final_text, student).move_to(ORIGIN)
                # 2. ANIMATION SEQUENCE (Total ~14s)
                # ---------------------
                # Part 1: Preparation (Dipping the knife) [0s - 4.5s]
                self.play(FadeIn(beaker_group), FadeIn(knife), run_time=1)
                self.wait(0.5)
                # Dip knife
                self.play(knife.animate.shift(DOWN * 2.5), run_time=1, rate_func=smooth)
                # Coat blade with indicator (change color)
                coated_blade = blade.copy().set_fill(GOLD, opacity=0.8)
                self.play(Transform(blade, coated_blade), run_time=0.5)
                # Lift knife
                self.play(knife.animate.shift(UP * 2.5), run_time=1, rate_func=smooth)
                self.wait(0.5)
                # Part 2: The Trick (Cutting the Lemon) [4.5s - 9s]
                # Transition: Remove beaker, bring in lemon, move knife
                self.play(
                    FadeOut(beaker_group),
                    FadeIn(lemon),
                    knife.animate.move_to(lemon.get_top() + UP * 1.5),
                    run_time=1.5
                )
                # Cut action
                self.play(knife.animate.shift(DOWN * 2), run_time=1, rate_func=linear)
                # Reaction: Show Red color
                self.play(
                    FadeIn(blood_splash, scale=0.1),
                    knife.animate.set_color(RED), # Knife also gets "bloody"
                    run_time=0.5
                )
                self.play(knife.animate.shift(UP * 0.5 + RIGHT * 0.5), run_time=1) # Pull back
                self.wait(0.5)
                # Part 3: The Science (Equation) [9s - 12s]
                # Move visual elements down to make room
                visuals = VGroup(lemon, blood_splash, knife)
                self.play(
                    visuals.animate.scale(0.7).to_edge(DL),
                    Write(equation),
                    run_time=2
                )
                self.wait(1)
                # Part 4: Conclusion [12s - 14.06s]
                self.play(
                    FadeOut(visuals),
                    FadeOut(equation),
                    FadeIn(conclusion_group),
                    run_time=1.5
                )
                # Simple happy animation
                self.play(student.animate.scale(1.1), run_time=0.5, rate_func=smooth)
                self.wait(0.56)
        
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
