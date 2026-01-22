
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
                # Scene 1: Introduction to Tastes and Natural Indicators - Part 6
        # Narration: Rani and Sai story - Curry stain on white shirt turns red with soap (Turmeric + Base).
        # 1. Define the Shirt (A patch of white cloth)
        cloth = RoundedRectangle(corner_radius=0.5, height=5, width=5)
        cloth.set_fill(WHITE, opacity=1)
        cloth.set_stroke(GREY_B, width=2)
        # 2. Define the Stain (Cluster of circles looking like a spill)
        # Using deterministic positions for inner logic stability
        s1 = Circle(radius=0.4).shift(UP * 0.3 + LEFT * 0.2)
        s2 = Circle(radius=0.5).shift(DOWN * 0.2 + RIGHT * 0.1)
        s3 = Circle(radius=0.35).shift(UP * 0.4 + RIGHT * 0.4)
        s4 = Circle(radius=0.45).shift(DOWN * 0.3 + LEFT * 0.3)
        s5 = Circle(radius=0.3).shift(LEFT * 0.5)
        stain_group = VGroup(s1, s2, s3, s4, s5)
        stain_group.set_fill(YELLOW, opacity=0.8) # Turmeric color
        stain_group.set_stroke(width=0)
        stain_group.move_to(cloth.get_center())
        # Group cloth and stain
        shirt_assembly = VGroup(cloth, stain_group)
        # 3. Define the Soap
        soap_bar = RoundedRectangle(corner_radius=0.2, height=1.2, width=2.0)
        soap_bar.set_fill(BLUE_D, opacity=1)
        soap_bar.set_stroke(BLUE_E, width=2)
        soap_text = MathTex(r"\text{Soap}").scale(0.8).set_color(WHITE)
        soap_text.move_to(soap_bar.get_center())
        soap_group = VGroup(soap_bar, soap_text)
        soap_group.move_to(cloth.get_corner(UR) + RIGHT * 1) # Start off-ORIGIN
        # 4. Define Text Elements
        reaction_eq = MathTex(
            r"\text{Turmeric (Acid)} + \text{Soap (Base)} \rightarrow \text{Red Color}"
        )
        reaction_eq.scale(0.7)
        conclusion_text = MathTex(r"\text{Turmeric} = \text{Natural Indicator}")
        conclusion_text.scale(0.8)
        checkmark = MathTex(r"\checkmark").set_color(GREEN).scale(1.5)
        # --- ANIMATION SEQUENCE ---
        # Step 1: Introduce the stained shirt (Story Context)
        self.play(FadeIn(cloth), run_time=1.5)
        self.play(Create(stain_group), run_time=1.5)
        self.wait(1)
        # Step 2: Introduce Soap and Rubbing Action
        self.play(
            FadeIn(soap_group, shift=LEFT),
            run_time=1
        )
        self.play(
            soap_group.animate.move_to(stain_group.get_center()),
            run_time=1,
            rate_func=smooth
        )
        # Rubbing animation loop + Color Change
        # We scrub left/right while changing the stain color to RED
        self.play(
            soap_group.animate.shift(RIGHT * 0.5 + UP * 0.2).set_rate_func(linear),
            stain_group.animate.set_fill(RED).set_color(RED), # Chemical reaction visual
            run_time=0.8
        )
        self.play(
            soap_group.animate.shift(LEFT * 1 + DOWN * 0.4).set_rate_func(linear),
            run_time=0.8
        )
        self.play(
            soap_group.animate.shift(RIGHT * 0.5 + UP * 0.2).set_rate_func(linear),
            run_time=0.8
        )
        # Move soap away
        self.play(
            FadeOut(soap_group, shift=RIGHT),
            run_time=1
        )
        # Step 3: Explanation (Equation)
        # Shift shirt to left to make room for text
        self.play(
            shirt_assembly.animate.scale(0.6).to_edge(LEFT),
            run_time=1.5
        )
        reaction_eq.next_to(shirt_assembly, RIGHT, buff=0.5).shift(UP * 1)
        self.play(Write(reaction_eq), run_time=3)
        self.wait(2)
        # Step 4: Conclusion (Natural Indicator)
        conclusion_text.next_to(reaction_eq, DOWN, buff=1)
        checkmark.next_to(conclusion_text, RIGHT, buff=0.3)
        self.play(Write(conclusion_text), run_time=2)
        self.play(
            FadeIn(checkmark, scale=0.5),
            Flash(checkmark, color=GREEN, line_length=0.2),
            run_time=1.5
        )
        # Final hold to match narration duration (~24.284s total)
        # Current approx time: 1.5+1.5+1+1+1+0.8+0.8+0.8+1+1.5+3+2+2+1.5 = ~19.4s
        self.wait(5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 24.284
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
