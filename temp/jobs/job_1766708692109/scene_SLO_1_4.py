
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
        # Setup the floor
        floor = Line(start=DL * 4 + LEFT * 2, end=DR * 4 + RIGHT * 2, color=GREY)
        # Create the "Magic Cloud" (Probability distribution)
        # Using a VGroup of semi-transparent dots to represent mist/probability
        cloud_particles = VGroup()
        for _ in range(80):
            # Random position within a cloud-like radius
            x_pos = random.uniform(-2, 2)
            y_pos = random.uniform(-1, 2)
            dot = Dot(point=[x_pos, y_pos, 0], radius=0.08, color=TEAL)
            dot.set_opacity(random.uniform(0.2, 0.6))
            cloud_particles.add(dot)
        # Create the "Observer" (The Eye)
        sclera = Ellipse(width=2.5, height=1.4, color=WHITE, fill_opacity=1, stroke_color=GREY)
        iris = Circle(radius=0.45, color=BLUE_D, fill_opacity=1)
        pupil = Circle(radius=0.2, color=BLACK, fill_opacity=1)
        glint = Circle(radius=0.08, color=WHITE, fill_opacity=0.8).move_to(pupil.get_center() + UL * 0.1)
        eye_group = VGroup(sclera, iris, pupil, glint).move_to(UP * 2.5)
        # Create the final Solid Ball
        solid_ball = Circle(radius=0.3, color=TEAL, fill_opacity=1)
        solid_ball.next_to(floor, UP, buff=0) # Sits on the floor
        # Educational Label
        collapse_text = Text("Measurement / Observation", font_size=32, color=YELLOW)
        collapse_text.next_to(eye_group, UP)
        # --- ANIMATION SEQUENCE (approx 11.06s) ---
        # 1. Initial State: Cloud hovering (2.0s)
        self.add(floor, cloud_particles)
        # Subtle jitter to show the cloud is "alive/uncertain"
        self.play(
            cloud_particles.animate.shift(UP * 0.2),
            run_time=1.0,
            rate_func=wiggle
        )
        self.wait(1.0)
        # 2. The "Peek": Eye opens/appears (2.0s)
        # "The very moment you peek to see where the ball is..."
        self.play(
            FadeIn(eye_group, shift=DOWN * 0.5),
            run_time=1.5
        )
        self.play(Write(collapse_text), run_time=0.5)
        # 3. The Collapse: Cloud becomes Ball (1.0s)
        # "...the cloud vanishes instantly! Poof!"
        self.play(
            ReplacementTransform(cloud_particles, solid_ball),
            run_time=0.4,
            rate_func=rush_into
        )
        # 4. The Sparkle/Flash (1.0s)
        # Visual "Poof" effect
        self.play(
            Flash(solid_ball, color=YELLOW, line_length=0.6, num_lines=12, flash_radius=0.5),
            run_time=0.6
        )
        # 5. Idle/Sparkle effect (5.06s)
        # "...The ball appears in just one solid spot again."
        # Create a subtle glowing pulse or sparkle
        sparkle_lines = VGroup()
        for angle in np.linspace(0, TAU, 8, endpoint=False):
            line = Line(start=ORIGIN, end=UP * 0.3, color=YELLOW).rotate(angle)
            line.move_to(solid_ball.get_center() + line.get_vector() * 1.5)
            sparkle_lines.add(line)
        self.play(
            FadeIn(sparkle_lines, scale=0.5),
            solid_ball.animate.set_color(TEAL_A), # Brighten slightly
            run_time=0.5
        )
        self.play(
            Rotate(sparkle_lines, angle=PI/4),
            FadeOut(sparkle_lines, scale=1.5),
            solid_ball.animate.set_color(TEAL), # Return to normal
            run_time=1.5
        )
        self.wait(3.06) # Fill remaining time to hit ~11.06s
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 11.06
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
