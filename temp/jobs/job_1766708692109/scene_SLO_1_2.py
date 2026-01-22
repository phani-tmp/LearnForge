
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
        # Scene 1: The Magic Hiding Cloud - Part 2
        # Logic: Ball transforms into a Gaussian distribution of dots (cloud) which expands.
        # 1. Setup the Room and Initial State
        room = Rectangle(width=10, height=6, color=GREY_C, stroke_width=4)
        ball = Circle(radius=0.4, color=BLUE, fill_opacity=1)
        ball.move_to(ORIGIN)
        self.add(room)
        # Narration Text Objects
        text_1 = Text("When you aren't looking, the ball doesn't stay in one spot.", font_size=28).next_to(room, UP)
        text_2 = Text("Instead, it turns into a fuzzy, magic cloud.", font_size=28).next_to(room, UP)
        text_3 = Text("This cloud spreads out, showing where the ball might be.", font_size=28).next_to(room, UP)
        # Mathematical Label (Required Text)
        # Represents Probability Density
        psi_label = Text(r"|\Psi|^2", color=BLUE_B).move_to(UR + DL*2)
        # 2. Define Cloud Particle Systems
        # We use a VGroup of Dots to represent the probability cloud.
        num_particles = 400
        # Function to generate cloud VGroups based on spread (sigma)
        def create_cloud(sigma, opacity):
            # Gaussian distribution: Dense center, wispy edges
            points = np.random.normal(loc=0, scale=sigma, size=(num_particles, 3))
            points[:, 2] = 0 # Ensure 2D (z=0)
            return VGroup(*[
                Dot(point=p, radius=0.05, color=BLUE, fill_opacity=opacity)
                for p in points
            ])
        # Cloud State A: Condensed (Just after ball dissolves)
        cloud_condensed = create_cloud(sigma=0.3, opacity=0.7)
        # Cloud State B: Expanded (Fills the room)
        cloud_expanded = create_cloud(sigma=2.0, opacity=0.3)
        # Cloud State C: Shimmer Target (Perturbed Expanded state)
        # Extract points from expanded cloud and add noise for movement effect
        points_expanded = np.array([d.get_center() for d in cloud_expanded])
        noise = np.random.normal(0, 0.15, size=(num_particles, 3))
        noise[:, 2] = 0
        points_shimmer = points_expanded + noise
        cloud_shimmer = VGroup(*[
            Dot(point=p, radius=0.05, color=BLUE, fill_opacity=0.3)
            for p in points_shimmer
        ])
        # 3. Animation Sequence (~13 seconds)
        # [0s - 3s] Intro: Show ball and first text
        self.play(FadeIn(ball), Write(text_1), run_time=2)
        self.wait(1)
        # [3s - 5.5s] Transformation: Ball -> Condensed Cloud
        self.play(
            ReplacementTransform(text_1, text_2),
            ReplacementTransform(ball, cloud_condensed),
            run_time=2
        )
        self.wait(0.5)
        # [5.5s - 9s] Expansion: Condensed Cloud -> Expanded Cloud
        self.play(
            ReplacementTransform(text_2, text_3),
            Transform(cloud_condensed, cloud_expanded), # cloud_condensed morphs into expanded shape
            FadeIn(psi_label),
            run_time=3.5
        )
        # [9s - 12s] Shimmer: Cloud moves slightly (Brownian-like motion)
        self.play(
            Transform(cloud_condensed, cloud_shimmer), # Continue transforming the active mobject
            run_time=3,
            rate_func=linear
        )
        # [12s - 12.956s] Final hold
        self.wait(0.956)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 12.956
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
