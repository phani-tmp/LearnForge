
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
                # ---------------------------------------------------------
        # SCENE SETUP & ASSETS
        # ---------------------------------------------------------
        # 1. Define the Turmeric Particle (Yellow)
        # Using a Circle to represent the particle/atom view
        turmeric_particle = Circle(radius=1.2, color=YELLOW, fill_opacity=0.8)
        turmeric_particle.shift(LEFT * 3)
        t_label = Text("Turmeric", font_size=28).next_to(turmeric_particle, DOWN)
        t_sub_label = Text("(Pasupu)", font_size=24, color=YELLOW).next_to(t_label, DOWN)
        turmeric_group = VGroup(turmeric_particle, t_label, t_sub_label)
        # 2. Define the Soap/Base Particle (Teal/Blue)
        soap_particle = Circle(radius=1.0, color=TEAL, fill_opacity=0.8)
        soap_particle.shift(RIGHT * 3)
        s_label = Text("Soap / Base", font_size=28).next_to(soap_particle, DOWN)
        s_sub_label = Text("(Ksharam)", font_size=24, color=TEAL).next_to(s_label, DOWN)
        soap_group = VGroup(soap_particle, s_label, s_sub_label)
        # ---------------------------------------------------------
        # ANIMATION SEQUENCE (Total ~24.764s)
        # ---------------------------------------------------------
        # PHASE 1: Introduction (0s - 4s)
        # Introduce the two substances
        self.play(
            FadeIn(turmeric_group, shift=RIGHT),
            FadeIn(soap_group, shift=LEFT),
            run_time=3,
            rate_func=linear
        )
        self.wait(1)
        # PHASE 2: Interaction (4s - 9s)
        # Narrator: "Soap contains a Base. When they meet..."
        # Move soap particle to touch turmeric particle
        self.play(
            soap_group.animate.next_to(turmeric_particle, RIGHT, buff=-0.3), # Negative buff for overlap/contact
            run_time=3,
            rate_func=smooth
        )
        self.wait(2)
        # PHASE 3: Reaction & Color Change (9s - 15s)
        # Narrator: "...it turns red."
        # Change Turmeric color to Red
        self.play(
            turmeric_particle.animate.set_color(RED),
            run_time=2,
            rate_func=linear
        )
        # Display the Chemical Equation logic
        # Text: Turmeric + Base = Red
        equation = MathTex(r"\text{Turmeric} + \text{Base} \rightarrow \text{Red Color}")
        equation.to_edge(UP)
        equation.set_color_by_tex("Red", RED)
        equation.set_color_by_tex("Turmeric", YELLOW)
        equation.set_color_by_tex("Base", TEAL)
        # Telugu translation text
        telugu_text = Text("పసుపు + క్షారం = ఎరుపు", font_size=32, color=RED)
        telugu_text.next_to(equation, DOWN)
        self.play(
            Write(equation),
            FadeIn(telugu_text),
            run_time=3
        )
        self.wait(1)
        # PHASE 4: Generalization & Other Examples (15s - 24.764s)
        # Narrator: "That is why we call turmeric an Indicator."
        # Clear ORIGIN stage slightly
        self.play(
            VGroup(turmeric_group, soap_group).animate.scale(0.7).to_edge(DL),
            FadeOut(equation),
            FadeOut(telugu_text),
            run_time=2
        )
        # Definition Text
        indicator_def = Text("Indicator: Detects Bases", font_size=40, color=GOLD)
        indicator_def.to_edge(UP)
        self.play(Write(indicator_def), run_time=1.5)
        # Show Lime Water Example (Geometric Beaker)
        # Drawing a simple beaker shape
        beaker_body = VGroup(
            Line(UL, DL),
            Line(DL, DR),
            Line(DR, UR)
        ).set_stroke(width=4, color=WHITE).scale(0.5)
        # Liquid inside
        liquid = Rectangle(width=1.5, height=1.0, color=BLUE, fill_opacity=0.5)
        liquid.move_to(beaker_body.get_bottom() + UP * 0.6)
        # Bubbles in liquid
        bubble1 = Circle(radius=0.05, color=WHITE, fill_opacity=0.5).move_to(liquid.get_center() + UP*0.1)
        bubble2 = Circle(radius=0.08, color=WHITE, fill_opacity=0.5).move_to(liquid.get_center() + DL*0.2)
        lime_water_visual = VGroup(beaker_body, liquid, bubble1, bubble2)
        lime_water_visual.move_to(RIGHT * 3)
        lime_label = Text("Lime Water", font_size=24).next_to(lime_water_visual, DOWN)
        lime_sub = Text("(Sunnapu Neeru)", font_size=20, color=BLUE).next_to(lime_label, DOWN)
        lime_group = VGroup(lime_water_visual, lime_label, lime_sub)
        self.play(Create(lime_group), run_time=2.5)
        # Final wait to hit exact timing
        self.wait(3.764)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 24.764
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
