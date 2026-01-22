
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
        # Scene 1: The Magic Wiggling Cloud - Part 3
        # Narration: "The cloud helps us play hide-and-seek. Where the cloud is thick and bright, 
        # that is where the tiny particle is most likely hiding. Where the cloud is thin, 
        # the particle is probably not there at all."
        # Setup the electron cloud (Probability Density)
        # We use a Gaussian distribution to simulate the orbital
        cloud_dots = VGroup()
        num_dots = 800
        random_points = np.random.normal(loc=0, scale=1.2, size=(num_dots, 3))
        random_points[:, 2] = 0  # Flatten to 2D plane
        for point in random_points:
            # Color gradient based on distance from center (brighter in center)
            dist = np.linalg.norm(point)
            opacity = max(0.2, 1 - (dist / 3.5))
            dot = Dot(point=point, radius=0.04, color=BLUE)
            dot.set_opacity(opacity)
            cloud_dots.add(dot)
        # Setup the Hidden Particle (The Electron)
        particle = Circle(radius=0.15, color=YELLOW, fill_opacity=1)
        particle.set_stroke(color=WHITE, width=2)
        particle.move_to(ORIGIN)
        particle.set_opacity(0) # Initially hidden
        # Setup the Magnifying Glass
        glass_rim = Circle(radius=1.2, color=GREY_A, stroke_width=6)
        glass_lens = Circle(radius=1.2, color=BLUE_E, fill_opacity=0.2).set_stroke(width=0)
        glass_handle = Line(
            start=glass_rim.get_bottom() + DL * 0.1, 
            end=glass_rim.get_bottom() + DL * 1.5, 
            color=ORANGE, 
            stroke_width=8
        )
        magnifying_glass = VGroup(glass_lens, glass_rim, glass_handle)
        magnifying_glass.move_to(LEFT * 4 + UP * 2) # Start off-center
        # Group for cleaner scene management
        scene_objects = VGroup(cloud_dots, particle, magnifying_glass)
        # --- ANIMATION SEQUENCE ---
        # 1. Intro: The Cloud is "Alive" (0s - 3s)
        # "The cloud helps us play hide-and-seek."
        self.play(FadeIn(cloud_dots, lag_ratio=0.1), run_time=2.0)
        # Add a subtle breathing effect to the cloud to show it's dynamic
        self.play(
            cloud_dots.animate.scale(1.05),
            run_time=1.0,
            rate_func=there_and_back
        )
        # 2. Highlight Density (3s - 6s)
        # "Where the cloud is thick and bright..."
        # Create a glow at the center to emphasize density
        center_glow = Dot(radius=1.5, color=BLUE_A).set_opacity(0.3)
        self.play(
            FadeIn(center_glow),
            run_time=1.5
        )
        self.wait(0.5)
        # "...that is where the tiny particle is most likely hiding."
        # Bring in the magnifying glass to the center
        self.play(
            magnifying_glass.animate.move_to(ORIGIN),
            FadeOut(center_glow), # Fade out the helper glow as glass arrives
            run_time=1.5
        )
        # Reveal the particle inside the glass
        self.play(
            particle.animate.set_opacity(1),
            particle.animate.scale(1.2), # Pop effect
            run_time=0.5
        )
        self.play(particle.animate.scale(1/1.2), run_time=0.5) # Settle back
        # 3. Low Density Areas (6s - 12.6s)
        # "Where the cloud is thin, the particle is probably not there at all."
        # Move glass to the low density area (Right side)
        target_point = RIGHT * 3.5
        self.play(
            magnifying_glass.animate.move_to(target_point),
            particle.animate.set_opacity(0), # Particle fades as glass leaves high density
            run_time=2.5
        )
        # Show emptiness in the thin area
        # We can wiggle the glass slightly to show "looking"
        self.play(
            magnifying_glass.animate.shift(RIGHT * 0.2),
            run_time=0.5
        )
        self.play(
            magnifying_glass.animate.shift(LEFT * 0.4),
            run_time=0.5
        )
        self.play(
            magnifying_glass.animate.shift(RIGHT * 0.2),
            run_time=0.5
        )
        # Fade out scene elements
        self.play(
            FadeOut(magnifying_glass),
            FadeOut(cloud_dots),
            run_time=1.0
        )
        # Final wait to align with 12.668s requirement
        self.wait(0.168)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 12.668
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
