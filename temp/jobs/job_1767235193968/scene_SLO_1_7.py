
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
                # Scene 1: Introduction to Tastes in Food and Substances (Ruchulu) - Part 7
        # Duration: Approximately 19.724 seconds
        # 1. Setup the "White Shirt" background.
        # 2. Create the "Turmeric Stain" (Yellow).
        # 3. Introduce "Soap" (Base).
        # 4. Animate scrubbing action.
        # 5. Transform Stain Yellow -> Red.
        # 6. Display Text explanation.
        shirt = Rectangle(width=7, height=6, color=GREY_A, fill_color=WHITE, fill_opacity=1)
        shirt.move_to(ORIGIN)
        # Create an organic looking stain using multiple circles
        stain_c1 = Circle(radius=0.6).shift(UP * 0.2 + LEFT * 0.2)
        stain_c2 = Circle(radius=0.5).shift(DOWN * 0.3 + RIGHT * 0.1)
        stain_c3 = Circle(radius=0.4).shift(UP * 0.4 + RIGHT * 0.4)
        stain_c4 = Circle(radius=0.3).shift(LEFT * 0.5 + DOWN * 0.2)
        stain = VGroup(stain_c1, stain_c2, stain_c3, stain_c4)
        stain.set_fill(YELLOW, opacity=0.9)
        stain.set_stroke(width=0)
        stain.move_to(ORIGIN)
        # Soap Object
        soap_body = RoundedRectangle(corner_radius=0.2, width=2.0, height=1.2, color=BLUE_E, fill_opacity=1)
        soap_text = MathTex(r"\text{Soap}", color=WHITE).scale(0.8)
        soap = VGroup(soap_body, soap_text)
        soap.move_to(UR * 2) # Start off-ORIGIN
        # Final Text
        indicator_label = MathTex(r"\text{Turmeric is a Natural Indicator}", color=RED)
        indicator_label.to_edge(UP)
        indicator_label.add_background_rectangle(color=BLACK, opacity=0.7, buff=0.2)
        # --- ANIMATION SEQUENCE ---
        # 00:00 - 00:03: Introduction to the stain
        self.play(
            FadeIn(shirt),
            run_time=1,
            rate_func=smooth
        )
        self.play(
            Create(stain),
            run_time=2,
            rate_func=smooth
        )
        # 00:03 - 00:05: Bring in the soap
        self.play(
            soap.animate.move_to(stain.get_center() + UP*0.2 + RIGHT*0.2),
            run_time=2,
            rate_func=smooth
        )
        # 00:05 - 00:11: Scrubbing Action and Color Change
        # We simulate scrubbing by moving the soap back and forth
        # The color changes progressively during the scrubbing
        # Scrub 1
        self.play(
            soap.animate.shift(DL * 0.5),
            run_time=0.5,
            rate_func=linear
        )
        self.play(
            soap.animate.shift(UR * 0.5),
            run_time=0.5,
            rate_func=linear
        )
        # Scrub 2 + Partial Color Change (Orange-ish transition logic visually represented by Red start)
        self.play(
            soap.animate.shift(DL * 0.5),
            stain.animate.set_color(ORANGE),
            run_time=0.5,
            rate_func=linear
        )
        self.play(
            soap.animate.shift(UR * 0.5),
            run_time=0.5,
            rate_func=linear
        )
        # Scrub 3 + Final Color Change (Red)
        self.play(
            soap.animate.shift(DL * 0.5),
            stain.animate.set_color(RED),
            run_time=0.5,
            rate_func=linear
        )
        self.play(
            soap.animate.shift(UR * 0.5),
            run_time=0.5,
            rate_func=linear
        )
        # Scrub 4 (Ensure it's really red)
        self.play(
            soap.animate.shift(DL * 0.5),
            run_time=0.5,
            rate_func=linear
        )
        self.play(
            soap.animate.shift(UR * 0.5),
            run_time=0.5,
            rate_func=linear
        )
        # 00:11 - 00:13: Move soap away to reveal the result
        self.play(
            soap.animate.move_to(UR * 3),
            run_time=2,
            rate_func=smooth
        )
        # 00:13 - 00:16: Show the text explanation
        self.play(
            Write(indicator_label),
            run_time=2,
            rate_func=smooth
        )
        # 00:16 - 00:19.724: Hold and Fade out
        self.wait(2.724) # Adjust to meet total duration requirement
        self.play(
            FadeOut(VGroup(shirt, stain, soap, indicator_label)),
            run_time=1
        )
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 19.724
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
