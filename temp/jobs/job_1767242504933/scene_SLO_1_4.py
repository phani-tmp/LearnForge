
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
                # Scene 1: Introduction to Tastes and Categorizing Food Substances - Part 4
        # 1. SETUP OBJECTS
        # -----------------------------------------
        # Define the glass shape
        def create_glass_setup(position):
            # Glass container (Open top)
            glass_outline = VGroup(
                Line(UL * 0.8 + LEFT * 0.2, DL * 0.8 + LEFT * 0.1),  # Left wall
                Line(DL * 0.8 + LEFT * 0.1, DR * 0.8 + RIGHT * 0.1), # Bottom
                Line(DR * 0.8 + RIGHT * 0.1, UR * 0.8 + RIGHT * 0.2) # Right wall
            ).set_stroke(WHITE, 4).move_to(position)
            # Liquid (Lemon Juice)
            liquid = Polygon(
                DL * 0.8 + LEFT * 0.1, 
                DR * 0.8 + RIGHT * 0.1,
                UR * 0.4 + RIGHT * 0.15,
                UL * 0.4 + LEFT * 0.15,
                color=YELLOW, fill_opacity=0.7, stroke_opacity=0
            ).move_to(glass_outline.get_bottom() + UP * 0.6) # Adjust to sit at bottom
            return VGroup(glass_outline, liquid), liquid
        # Create Left Glass (for Salt) and Right Glass (for Sugar)
        glass_group_1, liquid_1 = create_glass_setup(LEFT * 3)
        glass_group_2, liquid_2 = create_glass_setup(RIGHT * 3)
        # Labels
        label_lemon = MathTex(r"\text{Lemon Juice}", color=YELLOW).scale(0.8)
        label_lemon.next_to(glass_group_1, UP)
        label_lemon_copy = label_lemon.copy().next_to(glass_group_2, UP)
        # Spoon for stirring
        spoon = VGroup(
            Line(UP * 1.5, DOWN * 0.5, color=GREY),
            Ellipse(width=0.4, height=0.6, color=GREY, fill_opacity=0.5).move_to(DOWN * 0.5)
        ).scale(0.8)
        # 2. ANIMATION SEQUENCE
        # -----------------------------------------
        # Phase 1: Introduction (0s - 3s)
        self.play(
            FadeIn(glass_group_1),
            FadeIn(glass_group_2),
            Write(label_lemon),
            Write(label_lemon_copy),
            run_time=2,
            rate_func=linear
        )
        self.wait(1)
        # Phase 2: Adding Salt (Left Glass) (3s - 8s)
        # Create salt particles
        salt_particles = VGroup(*[
            Dot(radius=0.04, color=WHITE).move_to(glass_group_1.get_top() + UP + (RIGHT * (i*0.1 - 0.2)))
            for i in range(5)
        ])
        label_salt = MathTex(r"+ \text{ Salt}", color=WHITE).scale(0.8).next_to(label_lemon, RIGHT, buff=0.1)
        label_combined_1 = VGroup(label_lemon, label_salt)
        # Animate pouring salt
        self.play(
            FadeIn(salt_particles, run_time=0.5),
            Write(label_salt, run_time=1)
        )
        self.play(
            salt_particles.animate.move_to(liquid_1.get_center()).set_opacity(0),
            run_time=1.5,
            rate_func=linear
        )
        # Stirring animation
        spoon.move_to(glass_group_1.get_top() + UP*0.5)
        self.play(FadeIn(spoon), run_time=0.5)
        self.play(
            spoon.animate.shift(DOWN * 1.2),
            run_time=0.5,
            rate_func=smooth
        )
        # Wiggle spoon to simulate stirring
        for _ in range(2):
            self.play(
                Rotate(spoon, angle=0.2, about_point=spoon.get_bottom()),
                run_time=0.2, rate_func=linear
            )
            self.play(
                Rotate(spoon, angle=-0.4, about_point=spoon.get_bottom()),
                run_time=0.2, rate_func=linear
            )
            self.play(
                Rotate(spoon, angle=0.2, about_point=spoon.get_bottom()),
                run_time=0.2, rate_func=linear
            )
        self.play(FadeOut(spoon), run_time=0.5)
        # Phase 3: Adding Sugar (Right Glass) (8s - 12s)
        # Create sugar particles (slightly larger/greyer to distinguish slightly)
        sugar_particles = VGroup(*[
            Square(side_length=0.08, color=LIGHT_GREY, fill_opacity=0.8).move_to(glass_group_2.get_top() + UP + (RIGHT * (i*0.1 - 0.2)))
            for i in range(5)
        ])
        label_sugar = MathTex(r"+ \text{ Sugar}", color=LIGHT_GREY).scale(0.8).next_to(label_lemon_copy, RIGHT, buff=0.1)
        self.play(
            FadeIn(sugar_particles, run_time=0.5),
            Write(label_sugar, run_time=1)
        )
        self.play(
            sugar_particles.animate.move_to(liquid_2.get_center()).set_opacity(0),
            run_time=1.5,
            rate_func=linear
        )
        # Phase 4: Conclusion / Categorization (12s - 15.5s)
        # Question marks
        q_mark1 = MathTex("?").scale(2).set_color(RED).move_to(glass_group_1.get_center())
        q_mark2 = MathTex("?").scale(2).set_color(RED).move_to(glass_group_2.get_center())
        # Final text
        final_text = MathTex(r"\text{Taste Change} \rightarrow \text{Categorization}")
        final_text.move_to(DOWN * 2.5)
        self.play(
            FadeIn(q_mark1),
            FadeIn(q_mark2),
            run_time=1,
            rate_func=smooth
        )
        self.play(
            Write(final_text),
            liquid_1.animate.set_color(ORANGE), # Visual cue of taste change
            liquid_2.animate.set_color(GOLD),   # Visual cue of taste change
            run_time=2,
            rate_func=smooth
        )
        self.wait(0.572) # Padding to reach ~15.572s
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 15.572
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
