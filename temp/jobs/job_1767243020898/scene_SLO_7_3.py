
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
        # ASSET CREATION
        # ---------------------------------------------------------
        # 1. THE TAJ MAHAL (Stylized Geometric Representation)
        # Base platform
        taj_platform = Rectangle(width=4, height=0.2, color=GREY, fill_opacity=1)
        # Main building body
        taj_body = Rectangle(width=2.5, height=1.5, color=WHITE, fill_opacity=1).next_to(taj_platform, UP, buff=0)
        # The Dome
        taj_dome = Arc(radius=1.25, start_angle=0, angle=PI, color=WHITE, fill_opacity=1).next_to(taj_body, UP, buff=0)
        # Minarets (Pillars)
        minaret_l = Rectangle(width=0.2, height=2.5, color=WHITE, fill_opacity=1).next_to(taj_platform, UP, buff=0).shift(LEFT * 2)
        minaret_r = Rectangle(width=0.2, height=2.5, color=WHITE, fill_opacity=1).next_to(taj_platform, UP, buff=0).shift(RIGHT * 2)
        taj_mahal = VGroup(taj_platform, taj_body, taj_dome, minaret_l, minaret_r).move_to(ORIGIN)
        # 2. THE WALL (For Erosion)
        # A grid of small squares to represent bricks/surface
        wall_bricks = VGroup(*[
            Square(side_length=0.2, color=GREY_A, fill_opacity=1, fill_color=GREY_C)
            for _ in range(30)
        ]).arrange_in_grid(rows=5, cols=6, buff=0.05)
        # 3. THE SKIN (For Irritation)
        # A rounded rectangle representing a patch of skin
        skin_patch = RoundedRectangle(corner_radius=0.5, width=3, height=1.5, color=ORANGE, fill_opacity=1, fill_color=interpolate_color(ORANGE, WHITE, 0.5))
        # 4. ACID RAIN DROPS
        # Creating a function to generate rain for specific locations
        def create_rain(target_mobject, color=YELLOW, count=15):
            rain_group = VGroup()
            target_width = target_mobject.width
            target_top = target_mobject.get_top()[1] + 1.0
            for _ in range(count):
                x_pos = target_mobject.get_center()[0] + random.uniform(-target_width/2, target_width/2)
                y_pos = target_top + random.uniform(0, 1)
                drop = Line(start=[x_pos, y_pos, 0], end=[x_pos, y_pos-0.3, 0], color=color, stroke_width=2)
                rain_group.add(drop)
            return rain_group
        # Labels
        label_taj = MathTex(r"\text{Taj Mahal: } CaCO_3 + H_2SO_4").scale(0.6)
        label_erosion = MathTex(r"\text{Structural Erosion}").scale(0.6)
        label_skin = MathTex(r"\text{Skin Irritation}").scale(0.6)
        # ---------------------------------------------------------
        # ANIMATION SEQUENCE (Total ~12s)
        # ---------------------------------------------------------
        # --- PART 1: Taj Mahal & Discoloration (0s - 4.5s) ---
        self.play(FadeIn(taj_mahal, shift=UP), run_time=1.5)
        label_taj.next_to(taj_mahal, DOWN)
        self.play(Write(label_taj), run_time=1)
        # Generate Rain over Taj
        taj_rain = create_rain(taj_mahal, color=YELLOW_E, count=40)
        # Animate Rain Falling and Color Change
        self.play(
            FadeIn(taj_rain, shift=DOWN),
            taj_mahal.animate(run_time=2, rate_func=linear).set_color(GOLD_E), # Yellowing effect
            run_time=2
        )
        # --- PART 2: Split Screen Setup (4.5s - 6s) ---
        # Group Taj and its label, shrink and move left
        taj_group = VGroup(taj_mahal, label_taj, taj_rain)
        # Prepare Right Side elements
        wall_group = VGroup(wall_bricks, label_erosion).arrange(DOWN, buff=0.2)
        skin_group = VGroup(skin_patch, label_skin).arrange(DOWN, buff=0.2)
        right_side = VGroup(wall_group, skin_group).arrange(DOWN, buff=1).scale(0.8)
        self.play(
            taj_group.animate.scale(0.6).to_edge(LEFT),
            FadeIn(right_side, shift=LEFT),
            run_time=1.5,
            rate_func=smooth
        )
        # --- PART 3: Erosion and Irritation Effects (6s - 12s) ---
        # Create rain for the new objects
        wall_rain = create_rain(wall_bricks, color=YELLOW_E, count=20)
        skin_rain = create_rain(skin_patch, color=YELLOW_E, count=20)
        self.add(wall_rain, skin_rain)
        # Animate Rain Falling
        self.play(
            wall_rain.animate(rate_func=linear).shift(DOWN * 0.5).set_opacity(0),
            skin_rain.animate(rate_func=linear).shift(DOWN * 0.5).set_opacity(0),
            run_time=1
        )
        # Reset rain position for a loop effect (simulated by just fading back in or creating new)
        # Instead, we focus on the reaction
        # EFFECT 1: Wall Erosion (Randomly remove bricks)
        bricks_to_erode = [wall_bricks[i] for i in [0, 1, 5, 6, 12, 17, 23, 29]]
        erosion_anim = AnimationGroup(
            *[FadeOut(brick, scale=0.5) for brick in bricks_to_erode],
            lag_ratio=0.1
        )
        # EFFECT 2: Skin Irritation (Color change to Red)
        irritation_anim = skin_patch.animate.set_color(RED).set_fill(RED_E, opacity=1)
        # Execute Effects
        self.play(
            erosion_anim,
            irritation_anim,
            run_time=3
        )
        # Final Text highlight
        warning_text = MathTex(r"\text{Danger: } H^+ \text{ Ions}").set_color(RED).scale(0.8).next_to(taj_group, UP)
        self.play(Write(warning_text), run_time=1)
        self.wait(2)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 12.14
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
