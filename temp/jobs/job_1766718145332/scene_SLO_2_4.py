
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
                # Create the "Cloud" (Probability Density)
        # Using concentric circles with decreasing opacity to simulate a radial gradient/cloud
        cloud_layers = 40
        cloud = VGroup()
        for i in range(cloud_layers):
            # Quadratic falloff for density simulation
            radius = 0.1 + i * 0.08
            opacity = 0.15 * (1 - (i / cloud_layers))**2
            layer = Circle(
                radius=radius,
                stroke_width=0,
                fill_color=BLUE,
                fill_opacity=opacity
            )
            cloud.add(layer)
        # Create the Equation Label
        equation = MathTex(r"|\psi|^2", color=BLUE_A).next_to(cloud, UP, buff=0.5)
        # Create the Marble (The hidden particle)
        marble = VGroup(
            Dot(radius=0.15, color=YELLOW),
            Dot(radius=0.2, color=YELLOW).set_opacity(0.3),
            Circle(radius=0.25, stroke_width=2, color=GOLD).set_opacity(0.5)
        )
        marble.move_to(ORIGIN) # Center of the cloud
        # Create a stylized "Hand" reaching in
        # Abstract representation: Arm + Hand shape
        arm = Rectangle(width=4, height=0.3, color=GREY_B, fill_opacity=1, stroke_width=0)
        hand_palm = RoundedRectangle(corner_radius=0.2, width=0.6, height=0.5, color=GREY_B, fill_opacity=1, stroke_width=0)
        fingers = VGroup(*[
            RoundedRectangle(corner_radius=0.05, width=0.3, height=0.1, color=GREY_B, fill_opacity=1).shift(UP * j * 0.12)
            for j in range(-1, 2)
        ]).next_to(hand_palm, LEFT, buff=-0.1)
        hand_group = VGroup(arm, hand_palm, fingers)
        hand_group.arrange(LEFT, buff=-0.1)
        hand_group.rotate(15 * DEGREES)
        hand_group.move_to(RIGHT * 6 + UP * 1) # Start off screen
        # Group for scaling (Zoom effect)
        scene_group = VGroup(cloud, marble)
        # --- ANIMATION SEQUENCE (approx 9s) ---
        # 1. Intro: Show the cloud and equation (0s - 2.5s)
        # "So, the equation is just a way to draw the clouds."
        self.play(
            FadeIn(cloud, scale=0.8),
            Write(equation),
            run_time=2.0,
            rate_func=smooth
        )
        # 2. Emphasize density (2.5s - 4.5s)
        # "If the cloud is thick and fluffy..."
        self.play(
            cloud.animate.scale(1.1).set_color(BLUE_C),
            equation.animate.scale(0.8).set_opacity(0.7),
            run_time=2.0,
            rate_func=linear
        )
        # 3. Zoom In and Hand Enters (4.5s - 7.0s)
        # "...that is the best place to look..."
        # We simulate zoom by scaling the cloud up significantly and moving camera focus visually
        self.play(
            # Zoom effect
            cloud.animate.scale(2.5),
            FadeOut(equation),
            # Hand reaching in
            hand_group.animate.shift(LEFT * 5.5 + DOWN * 0.8),
            run_time=2.5,
            rate_func=smooth
        )
        # 4. Reveal Marble (7.0s - 9.0s)
        # "...for your hiding marble."
        # Hand pulls back slightly as marble is revealed
        self.play(
            FadeIn(marble, scale=0.5),
            hand_group.animate.shift(RIGHT * 0.5),
            Flash(marble, color=YELLOW, line_length=0.5, num_lines=8),
            run_time=2.0,
            rate_func=smooth
        )
        self.wait(0.044)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 9.044
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
