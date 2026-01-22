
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
                # Setup: Define objects for the apparatus
                # Test Tube (Left side)
                tt_left = Line(ORIGIN, UP * 2).move_to(LEFT * 3)
                tt_right = Line(ORIGIN, UP * 2).move_to(LEFT * 2)
                tt_bottom = Arc(radius=0.5, start_angle=PI, angle=-PI).move_to(LEFT * 2.5)
                test_tube = VGroup(tt_left, tt_right, tt_bottom).set_color(WHITE)
                # Beaker (Right side)
                beaker_left = Line(UP * 1.5, DOWN * 1.5).move_to(RIGHT * 2)
                beaker_right = Line(UP * 1.5, DOWN * 1.5).move_to(RIGHT * 4)
                beaker_bottom = Line(beaker_left.get_bottom(), beaker_right.get_bottom())
                beaker = VGroup(beaker_left, beaker_right, beaker_bottom).set_color(WHITE)
                # Lime Water (Initially clear/faint blue)
                lime_water = Rectangle(width=2, height=1.5).move_to(beaker.get_bottom() + UP * 0.75)
                lime_water.set_stroke(width=0)
                lime_water.set_fill(BLUE, opacity=0.2) # Clear liquid representation
                # Delivery Tube
                tube_p1 = test_tube.get_top() + DOWN * 0.2
                tube_p2 = tube_p1 + UP * 1
                tube_p3 = tube_p2 + RIGHT * 5.5
                tube_p4 = tube_p3 + DOWN * 2.5 # Into the beaker
                # FIX: Define delivery_tube as a single connected VMobject for MoveAlongPath
                # A VGroup of separate lines causes 'point_from_proportion' errors in MoveAlongPath
                delivery_tube = VMobject()
                delivery_tube.set_points_as_corners([tube_p1, tube_p2, tube_p3, tube_p4])
                delivery_tube.set_color(GREY_B).set_stroke(width=4)
                # Apparatus Group
                apparatus = VGroup(test_tube, beaker, lime_water, delivery_tube)
                # Matchstick Setup
                match_stick = Line(DOWN * 0.5, UP * 0.5, color=MAROON, stroke_width=6)
                match_head = Dot(color=RED).move_to(match_stick.get_top())
                flame = Ellipse(width=0.2, height=0.4, color=YELLOW).move_to(match_head.get_top() + UP * 0.1)
                flame.set_fill(YELLOW, opacity=0.8)
                match_group = VGroup(match_stick, match_head, flame).move_to(LEFT * 5 + UP * 1)
                # Labels
                label_co2 = MathTex(r"CO_2").next_to(test_tube, UP)
                label_extinguish = Text("Extinguishes Fire", font_size=24, color=RED).next_to(test_tube, UP * 3)
                label_milky = Text("Turns Lime Water Milky", font_size=24, color=WHITE).next_to(beaker, UP)
                # ---------------------------------------------------------
                # ANIMATION SEQUENCE (Total ~13.4s)
                # ---------------------------------------------------------
                # 1. Setup Scene (1.5s)
                self.play(
                    FadeIn(apparatus),
                    run_time=1.5
                )
                # 2. Matchstick Test (4.5s)
                # Bring match to test tube
                self.play(
                    match_group.animate.move_to(test_tube.get_top() + UP * 0.5 + RIGHT * 0.25),
                    run_time=1.5,
                    rate_func=smooth
                )
                # Extinguish flame immediately upon reaching the gas
                self.play(
                    FadeOut(flame),
                    FadeIn(label_extinguish),
                    run_time=0.5
                )
                self.wait(0.5)
                # Move extinguished match away
                self.play(
                    match_group.animate.move_to(LEFT * 6).set_opacity(0),
                    FadeOut(label_extinguish),
                    run_time=1.0
                )
                # 3. Gas passing to Lime Water (3.0s)
                # Create bubbles moving through tube
                bubbles = VGroup(*[Circle(radius=0.05, color=WHITE, fill_opacity=0.5) for _ in range(5)])
                # Set initial positions at start of tube
                for b in bubbles:
                    b.move_to(tube_p1)
                self.play(FadeIn(bubbles), run_time=0.5)
                # Animate bubbles traveling path
                # FIX: Use LaggedStart with the single path object to avoid error and timing issues
                bubble_anims = [MoveAlongPath(b, delivery_tube, rate_func=linear) for b in bubbles]
                self.play(
                    LaggedStart(*bubble_anims, lag_ratio=0.5, run_time=3.0)
                )
                self.remove(bubbles)
                # 4. Chemical Reaction: Lime Water turns Milky (2.5s)
                # Transformation of liquid
                milky_water = lime_water.copy().set_fill(WHITE, opacity=0.9).set_color(GREY_A)
                self.play(
                    ReplacementTransform(lime_water, milky_water),
                    FadeIn(label_milky),
                    run_time=2.0,
                    rate_func=smooth
                )
                # 5. Final Labeling (1.9s)
                # Label CO2 gas
                self.play(
                    Write(label_co2),
                    run_time=1.0
                )
                # Hold final state
                self.wait(0.9)
        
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
