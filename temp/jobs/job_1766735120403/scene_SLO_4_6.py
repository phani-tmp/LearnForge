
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
                # Scene 4: Predicting the Future - Multi-Token Prediction - Part 6
        # 1. SETUP & ASSETS
        # ---------------------------------------------------------
        # Define the Rocket Body (The Main Model)
        body = Rectangle(height=2.2, width=1.0, color=BLUE, fill_opacity=0.8)
        nose = Triangle(color=GREY_A, fill_opacity=1).scale(0.7).next_to(body, UP, buff=0)
        fin_l = Polygon(DL, UL, LEFT*1.5, color=BLUE_E, fill_opacity=1).scale(0.4).next_to(body, LEFT, buff=0, aligned_edge=DOWN)
        fin_r = Polygon(DR, UR, RIGHT*1.5, color=BLUE_E, fill_opacity=1).scale(0.4).next_to(body, RIGHT, buff=0, aligned_edge=DOWN)
        main_ship_label = MathTex(r"\text{Main Model}", font_size=20, color=WHITE).move_to(body)
        main_ship = VGroup(body, nose, fin_l, fin_r, main_ship_label)
        # Define the Boosters (MTP Modules)
        # Note: Positioned slightly detached initially to group them, then moved into place
        booster_shape_l = RoundedRectangle(corner_radius=0.1, height=1.8, width=0.35, color=RED, fill_opacity=0.9)
        booster_shape_r = booster_shape_l.copy()
        mtp_text_l = MathTex(r"\text{MTP}", font_size=18, color=WHITE).rotate(90*DEGREES).move_to(booster_shape_l)
        mtp_text_r = MathTex(r"\text{MTP}", font_size=18, color=WHITE).rotate(-90*DEGREES).move_to(booster_shape_r)
        booster_l = VGroup(booster_shape_l, mtp_text_l).next_to(body, LEFT, buff=0.15).align_to(body, DOWN)
        booster_r = VGroup(booster_shape_r, mtp_text_r).next_to(body, RIGHT, buff=0.15).align_to(body, DOWN)
        boosters = VGroup(booster_l, booster_r)
        # Full Rocket Group
        rocket = VGroup(main_ship, boosters).move_to(DOWN * 2)
        # Text Overlays
        option_a_text = MathTex(r"\textbf{Option A: Discard for Simplicity}", color=YELLOW).to_edge(UP)
        option_b_text = MathTex(r"\textbf{Option B: Keep for Speculative Speed}", color=GREEN).to_edge(UP)
        # Speed lines for Option B (created off-screen initially)
        speed_lines = VGroup(*[
            Line(start=UP, end=DOWN, color=GREY, stroke_opacity=0.5).scale(0.5 + i*0.1).move_to(
                RIGHT * (i - 2) * 2 + UP * 4
            ) for i in range(5)
        ])
        # 2. ANIMATION SEQUENCE
        # ---------------------------------------------------------
        # PART 1: The Launch (Narration: "So, what happens when the model is finished training...")
        self.play(DrawBorderThenFill(rocket), run_time=2)
        self.wait(0.5)
        # Simulate Engine Ignition (Wiggle)
        self.play(rocket.animate.shift(UP * 0.2), rate_func=linear, run_time=0.2)
        self.play(rocket.animate.shift(DOWN * 0.2), rate_func=linear, run_time=0.2)
        # Launch Upward
        self.play(
            rocket.animate.move_to(ORIGIN),
            rate_func=smooth,
            run_time=2
        )
        # PART 2: Option A - Discard (Narration: "...discard these MTP modules. Main model internalized planning...")
        self.play(Write(option_a_text), run_time=1)
        # Detach Animation
        self.play(
            booster_l.animate.shift(LEFT * 1.5 + DOWN * 1).set_opacity(0.5),
            booster_r.animate.shift(RIGHT * 1.5 + DOWN * 1).set_opacity(0.5),
            run_time=1.5
        )
        self.play(FadeOut(boosters), run_time=1)
        # Show Internalized Knowledge (Main Ship Glows Gold)
        self.play(
            body.animate.set_color(GOLD),
            main_ship_label.animate.set_color(BLACK),
            run_time=1.5
        )
        self.wait(1)
        # PART 3: Option B - Speculative Decoding (Narration: "...keep them for speculative decoding, speeding up...")
        # Reset for Option B visualization
        self.play(
            FadeOut(option_a_text),
            body.animate.set_color(BLUE),
            main_ship_label.animate.set_color(WHITE),
            run_time=1
        )
        self.play(Write(option_b_text))
        # Bring Boosters Back (Re-attach)
        # We reset their position first invisibly, then fade in moving towards ship
        booster_l.set_opacity(1).move_to(body.get_left() + LEFT*2)
        booster_r.set_opacity(1).move_to(body.get_right() + RIGHT*2)
        self.play(
            booster_l.animate.next_to(body, LEFT, buff=0.15).align_to(body, DOWN),
            booster_r.animate.next_to(body, RIGHT, buff=0.15).align_to(body, DOWN),
            run_time=1.5,
            rate_func=smooth
        )
        # Speculative Speed Mode (Glowing + Speed Lines)
        # Create a glowing aura
        aura = SurroundingRectangle(rocket, color=TEAL, buff=0.2, corner_radius=0.5)
        self.play(
            Create(aura),
            rocket.animate.shift(UP * 0.5), # Move slightly higher to show speed
            run_time=1
        )
        # Animate Speed Lines passing by to simulate high velocity
        self.play(
            MoveAlongPath(speed_lines, Line(UP*3, DOWN*3)),
            FadeIn(speed_lines, rate_func=linear),
            run_time=0.5
        )
        self.play(
            speed_lines.animate.shift(DOWN * 8),
            rate_func=linear,
            run_time=1.5
        )
        self.play(FadeOut(speed_lines), FadeOut(aura), FadeOut(rocket), FadeOut(option_b_text), run_time=1)
        self.wait(1)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 21.26
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
