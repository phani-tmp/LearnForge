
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
                The Docker error in the log (Cannot connect to the Docker daemon) indicates a system-level configuration issue where the Docker service is not running or accessible. However, regarding the Python code itself, there is a NameError risk with the non-standard color GREY_PINK, and a logical inconsistency in the ReplacementTransform if water_level.copy() is used (the liquid wouldn't appear to leave the first beaker).
        Here is the corrected code with GREY_PINK changed to PINK and the transform logic adjusted.
                # ---------------------------------------------------------
                # ASSETS GENERATION
                # ---------------------------------------------------------
                # 1. Hibiscus Flower Geometry
                center = Dot(color=YELLOW, radius=0.15)
                petals = VGroup()
                for i in range(5):
                    petal = Ellipse(width=0.6, height=1.5, color=RED, fill_opacity=0.8)
                    petal.set_stroke(color=MAROON, width=1)
                    # Position petal radially
                    angle = i * (TAU / 5)
                    petal.rotate(angle)
                    # Shift outward from center based on rotation
                    petal.shift(0.8 * np.array([np.sin(angle), np.cos(angle), 0])) 
                    petals.add(petal)
                flower = VGroup(petals, center).move_to(LEFT * 4 + UP * 1)
                # 2. Beaker (Hot Water) Geometry
                beaker_outline = VGroup(
                    Line(LEFT + UP, LEFT + DOWN),
                    Line(LEFT + DOWN, RIGHT + DOWN),
                    Line(RIGHT + DOWN, RIGHT + UP)
                ).set_stroke(WHITE, 3).scale(0.8)
                water_level = Rectangle(width=1.6, height=1.5, color=BLUE_A, fill_opacity=0.4)
                water_level.set_stroke(width=0).move_to(beaker_outline.get_bottom() + UP * 0.75)
                beaker_group = VGroup(water_level, beaker_outline).move_to(ORIGIN + DOWN * 0.5)
                # Steam lines to indicate heat
                steam_lines = VGroup(*[
                    Line(ORIGIN, UP * 0.5).set_stroke(GREY, 2).move_to(beaker_group.get_top() + UP * 0.2 + RIGHT * (i - 0.5) * 0.4)
                    for i in range(3)
                ])
                # 3. Clean Glass Geometry
                glass_outline = beaker_outline.copy()
                clean_liquid = Rectangle(width=1.6, height=1.5, color=MAROON, fill_opacity=0.8)
                clean_liquid.set_stroke(width=0).move_to(glass_outline.get_bottom() + UP * 0.75)
                glass_group = VGroup(clean_liquid, glass_outline).move_to(RIGHT * 4 + DOWN * 0.5)
                # Labels
                hot_water_label = MathTex(r"H_2O", color=BLUE).next_to(beaker_group, UP)
                indicator_text = Text("మందార సూచిక", font_size=32, color=RED).next_to(glass_group, UP)
                eng_label = Text("(Hibiscus Indicator)", font_size=24, color=WHITE).next_to(indicator_text, DOWN)
                # ---------------------------------------------------------
                # ANIMATION SEQUENCE (Total ~19s)
                # ---------------------------------------------------------
                # Phase 1: Show Flower and Pluck Petals (0s - 5s)
                self.play(FadeIn(flower), run_time=1)
                self.wait(0.5)
                # Animate petals detaching and moving towards the center (simulating plucking/collecting)
                # Then moving to a holding position above the beaker area
                pile_location = UP * 2
                self.play(
                    petals.animate.arrange(buff=0.1).scale(0.5).move_to(pile_location),
                    FadeOut(center),
                    run_time=2.5,
                    rate_func=smooth
                )
                self.wait(1)
                # Phase 2: Beaker Setup and Adding Petals (5s - 9s)
                self.play(
                    Create(beaker_outline),
                    FadeIn(water_level),
                    Write(hot_water_label),
                    run_time=1.5
                )
                # Indicate heat
                self.play(
                    FadeIn(steam_lines, shift=UP * 0.5),
                    run_time=1
                )
                # Drop petals into water
                self.play(
                    petals.animate.move_to(water_level.get_center()).set_opacity(0.5),
                    FadeOut(hot_water_label), # Clear space
                    run_time=1.5,
                    rate_func=linear
                )
                # Phase 3: Time-lapse Color Change (9s - 14s)
                # Water turns from Blue/Clear to Pink/Purple
                # Petals fade out slightly more as they lose color
                self.play(
                    water_level.animate.set_color(MAROON).set_opacity(0.7),
                    petals.animate.set_color(PINK).set_opacity(0.2), # Fixed invalid color GREY_PINK
                    steam_lines.animate.set_opacity(0.2), # Steam fades over time
                    run_time=4,
                    rate_func=linear
                )
                self.wait(1)
                # Phase 4: Straining and Labeling (14s - 19s)
                # Move the liquid to the clean glass, leave the old petals behind
                # Visual trick: Fade out old beaker contents, Fade in new glass with liquid
                # Using a transform to show the liquid moving
                arrow = Arrow(beaker_group.get_right(), glass_group.get_left(), buff=0.2, color=GREY)
                self.play(
                    Grow
        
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
