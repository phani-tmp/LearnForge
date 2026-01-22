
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
        # Scene 1: The Magic Cloud - Part 2
        # Narration: "This is where the Schrödinger equation helps us. It acts like a map for this magic cloud, telling us exactly how the cloud moves, wiggles, and changes its shape."
        # 1. Setup Grid
        # A faint mathematical grid to represent the coordinate system/map
        grid = NumberPlane(
            background_line_style={
                "stroke_color": GREY,
                "stroke_width": 1,
                "stroke_opacity": 0.3
            },
            axis_config={"include_numbers": False}
        )
        # 2. Setup The Schrödinger Equation
        # Using Text as per Critical Requirements
        schrodinger_eq = Text(
            r"i\hbar \frac{\partial}{\partial t}\Psi = \hat{H}\Psi",
            color=WHITE
        ).to_edge(UP).scale(0.8)
        # 3. Setup The Cloud (S-Orbital shape initially)
        # We create a glowing effect by layering multiple circles with decreasing opacity
        # We construct it as two overlapping parts to facilitate the morph into two lobes later
        layers = 15
        max_radius = 1.5
        # Left/Top component (initially at center)
        s_cloud_part1 = VGroup(*[
            Circle(radius=r, color=BLUE, fill_opacity=0.05, stroke_width=0)
            for r in [max_radius * (i+1)/layers for i in range(layers)]
        ]).move_to(ORIGIN)
        # Right/Bottom component (initially at center)
        s_cloud_part2 = VGroup(*[
            Circle(radius=r, color=BLUE, fill_opacity=0.05, stroke_width=0)
            for r in [max_radius * (i+1)/layers for i in range(layers)]
        ]).move_to(ORIGIN)
        # Combine into one object
        cloud = VGroup(s_cloud_part1, s_cloud_part2)
        # 4. Define Target Shape (P-Orbital shape - Lobes)
        # We create the target state where the two parts have separated
        p_cloud_part1 = s_cloud_part1.copy().move_to(LEFT * 1.2).set_color(TEAL)
        p_cloud_part2 = s_cloud_part2.copy().move_to(RIGHT * 1.2).set_color(TEAL)
        p_cloud_target = VGroup(p_cloud_part1, p_cloud_part2)
        # --- ANIMATION SEQUENCE (approx 9.9s) ---
        # 0s - 2s: Fade in Grid and Initial Cloud
        self.play(
            Create(grid, run_time=2),
            FadeIn(cloud, scale=0.5, run_time=2)
        )
        # 2s - 4.5s: "This is where the Schrödinger equation helps us..."
        # Write the equation
        self.play(
            Write(schrodinger_eq),
            run_time=2.5
        )
        # 4.5s - 7.5s: "...telling us exactly how the cloud moves, wiggles, and changes its shape."
        # Morph from Sphere (S) to Lobes (P)
        # We use ReplacementTransform to smoothly separate the two internal groups
        self.play(
            Transform(cloud, p_cloud_target),
            run_time=3
        )
        # 7.5s - 9.9s: Pulse effect (Heartbeat)
        # Gentle scaling up and down to simulate "wiggling/living"
        self.play(
            cloud.animate.scale(1.1),
            run_time=1.2,
            rate_func=there_and_back
        )
        self.play(
            cloud.animate.scale(1.05),
            run_time=1.2,
            rate_func=there_and_back
        )
        # Final wait to fill remaining time
        self.wait(0.03)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 9.932
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
