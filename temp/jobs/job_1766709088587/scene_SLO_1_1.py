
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
        # Setup the environment
        table = Line(LEFT * 5, RIGHT * 5, color=WHITE, stroke_width=2).shift(DOWN * 2)
        # Create the "Hard Marble"
        # Using a Circle with high opacity to represent a solid object
        marble_body = Circle(radius=0.4, color=GREY_A, fill_color=GREY, fill_opacity=1)
        # Add a glint to make it look spherical/shiny
        marble_glint = Dot(radius=0.05, color=WHITE).move_to(marble_body.get_center() + UR * 0.2)
        marble = VGroup(marble_body, marble_glint).next_to(table, UP, buff=0)
        # Create the "Quantum Cloud" (Mist)
        # A VGroup of many small, semi-transparent dots to represent probability density
        cloud_particles = VGroup()
        # Generating a Gaussian distribution of points
        for _ in range(200):
            # Random offsets using numpy (simulating normal distribution for fuzziness)
            # Note: Using standard random logic compatible with Manim
            x_off = np.random.normal(0, 0.35)
            y_off = np.random.normal(0, 0.35)
            particle = Dot(point=[x_off, y_off, 0], radius=0.06, color=BLUE)
            particle.set_fill(BLUE, opacity=0.3) # Low opacity for "cloud" effect
            cloud_particles.add(particle)
        # Move cloud to start position (same as marble)
        cloud_particles.move_to(marble.get_center())
        # Narration Text Objects
        text_marble = Text("Imagine a tiny particle...", font_size=32).to_edge(UP)
        text_transition = Text("Not as a hard marble...", font_size=32).to_edge(UP)
        text_cloud = Text("...but as a fuzzy, glowing cloud.", font_size=32, color=BLUE).to_edge(UP)
        # --- ANIMATION SEQUENCE (Total ~11.876s) ---
        # 1. Intro: Show Marble on Table (2.5s)
        self.play(
            Create(table),
            FadeIn(marble, shift=DOWN),
            Write(text_marble),
            run_time=2.0
        )
        self.wait(0.5)
        # 2. Narration Shift (1.0s)
        self.play(
            ReplacementTransform(text_marble, text_transition),
            run_time=1.0
        )
        # 3. The Dissolve: Marble becomes Cloud (3.0s)
        # Using ReplacementTransform to morph the solid shape into the particle group
        self.play(
            ReplacementTransform(marble, cloud_particles),
            FadeOut(text_transition),
            FadeIn(text_cloud),
            run_time=3.0
        )
        # 4. Expansion and Hover (3.0s)
        # The cloud expands (uncertainty increases) and floats up from the table
        self.play(
            cloud_particles.animate.scale(1.8).shift(UP * 1.5),
            run_time=3.0
        )
        # 5. Quantum Breathing & Label (2.376s)
        # Add a Text label for the probability density function
        label = Text(r"|\psi|^2", color=BLUE_B).next_to(cloud_particles, RIGHT)
        # Animate a slight "breathing" motion to show it's dynamic, while writing label
        self.play(
            cloud_particles.animate.scale(1.1).set_opacity(0.25),
            Write(label),
            run_time=2.0,
            rate_func=there_and_back
        )
        # Final brief pause to hit timing
        self.wait(0.376)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 11.876
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
