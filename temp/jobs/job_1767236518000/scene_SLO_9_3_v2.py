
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
                Here is the corrected code. The primary error in the log was due to a Docker environment issue, but there were also logical issues in the animation code where objects (corrosion_layer and toxic_text) were being animated without properly being added to the scene first.
                # 1. SETUP & ASSETS
                # Colors
                COPPER_COLOR = "#B87333"
                VERDIGRIS_COLOR = TEAL  # Green corrosion
                PICKLE_COLOR = RED_E
                CERAMIC_COLOR = GREY_A
                # Divider Line
                divider = Line(UP * 3.5, DOWN * 3.5, stroke_width=2, color=GREY)
                # --- LEFT SIDE: COPPER VESSEL ---
                # Stylized Copper Bowl
                copper_body = Arc(radius=1.5, start_angle=PI, angle=PI, color=COPPER_COLOR, stroke_width=8)
                copper_rim = Ellipse(width=3.0, height=0.6, color=COPPER_COLOR, stroke_width=6)
                copper_rim.move_to(copper_body.get_top())
                # Liquid inside Copper (Semi-circle filled)
                copper_liquid = Arc(radius=1.4, start_angle=PI, angle=PI, color=PICKLE_COLOR, fill_opacity=0.8, stroke_width=0)
                copper_liquid.move_to(copper_body.get_center())
                # Corrosion Layer (Green layer on top of liquid/inner wall)
                corrosion_layer = Arc(radius=1.45, start_angle=PI, angle=PI, color=VERDIGRIS_COLOR, stroke_width=6)
                corrosion_layer.move_to(copper_body.get_center())
                corrosion_layer.set_stroke(opacity=0) # Invisible initially
                copper_group = VGroup(copper_liquid, copper_body, copper_rim, corrosion_layer).move_to(LEFT * 3.5)
                copper_label = Text("Copper/Brass Vessel", font_size=24, color=COPPER_COLOR).next_to(copper_group, DOWN)
                # --- RIGHT SIDE: CERAMIC JAR (JAADI) ---
                # Stylized Jar
                ceramic_body = Circle(radius=1.2, color=WHITE, fill_color=CERAMIC_COLOR, fill_opacity=1, stroke_width=4)
                ceramic_neck = Rectangle(width=1.0, height=0.6, color=WHITE, fill_color=CERAMIC_COLOR, fill_opacity=1)
                ceramic_neck.move_to(ceramic_body.get_top() + DOWN * 0.2)
                ceramic_rim = RoundedRectangle(corner_radius=0.1, width=1.2, height=0.3, color=WHITE, fill_color=CERAMIC_COLOR, fill_opacity=1)
                ceramic_rim.move_to(ceramic_neck.get_top())
                # Decorative brown band for traditional look
                band = Line(LEFT*1.1, RIGHT*1.1, color=MAROON, stroke_width=8).move_to(ceramic_body.get_center())
                ceramic_group = VGroup(ceramic_neck, ceramic_body, ceramic_rim, band).move_to(RIGHT * 3.5)
                ceramic_label = Text("Ceramic/Glass Jar", font_size=24, color=WHITE).next_to(ceramic_group, DOWN)
                # 2. ANIMATION SEQUENCE
                # Intro: Split Screen (0s - 3s)
                self.play(Create(divider), run_time=1, rate_func=smooth)
                self.play(
                    FadeIn(copper_group[1], shift=UP), # Body
                    FadeIn(copper_group[2], shift=UP), # Rim
                    FadeIn(ceramic_group, shift=UP),
                    Write(copper_label),
                    Write(ceramic_label),
                    run_time=2
                )
                # Action: Pouring/Filling (3s - 6s)
                # Simulate filling by fading in the liquid shape
                self.play(
                    FadeIn(copper_liquid, run_time=2),
                    # Indicate ceramic is full too (just a flash of color or logical implication, 
                    # keeping it simple as ceramic is opaque)
                    ceramic_group.animate.set_color(WHITE), 
                    run_time=2
                )
                self.wait(1)
                # Reaction: Corrosion on Copper (6s - 11s)
                # Equation appearing
                reaction_eq = MathTex(
                    r"\text{Acid} + \text{Metal} \rightarrow \text{Toxic Salt} + H
        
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
