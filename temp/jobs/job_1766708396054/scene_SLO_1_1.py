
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
        # 1. Setup the Scene Environment
        # Use a geometric style for the table
        table_line = Line(start=LEFT * 5, end=RIGHT * 5).shift(DOWN * 2)
        table_line.set_stroke(width=4, color=GREY)
        # 2. Create the Marble (Classical Object)
        # A circle with a sheen to make it look spherical
        marble_body = Circle(radius=0.5, color=BLUE, fill_opacity=1)
        marble_sheen = Ellipse(width=0.25, height=0.15, color=WHITE, fill_opacity=0.6)
        marble_sheen.move_to(marble_body.get_center() + UL * 0.2)
        marble_group = VGroup(marble_body, marble_sheen)
        marble_group.next_to(table_line, UP, buff=0)
        # Labels using Text as required
        pos_label = Text(r"\text{Position: } (x, y)", font_size=36)
        pos_label.next_to(marble_group, UP, buff=1)
        arrow = Arrow(start=pos_label.get_bottom(), end=marble_group.get_top(), buff=0.1, color=YELLOW)
        # 3. Create the Quantum Cloud (VGroup of dots)
        # We create a probability density visualization using many semi-transparent dots
        cloud_particles = VGroup()
        # Generate 80 dots with a Gaussian-like distribution
        for _ in range(80):
            # Random radius with bias towards center
            r = np.random.triangular(0, 0.5, 1.5) 
            theta = np.random.uniform(0, 2 * PI)
            # Convert polar to cartesian
            x_pos = r * np.cos(theta)
            y_pos = r * np.sin(theta)
            # Create dot
            dot = Dot(point=np.array([x_pos, y_pos, 0]), radius=0.06, color=TEAL)
            # Opacity fades at edges
            opacity = max(0.1, 1 - (r / 1.5))
            dot.set_opacity(opacity)
            cloud_particles.add(dot)
        # Center the cloud where the marble is
        cloud_particles.move_to(marble_group.get_center())
        # Add a faint glow background
        cloud_glow = Circle(radius=1.8, color=TEAL, fill_opacity=0.1, stroke_width=0)
        cloud_glow.move_to(cloud_particles.get_center())
        quantum_cloud = VGroup(cloud_glow, cloud_particles)
        quantum_label = Text(r"\text{Probability Cloud } |\psi|^2", font_size=36, color=TEAL)
        quantum_label.move_to(pos_label.get_center())
        # ---------------------------------------------------------
        # ANIMATION SEQUENCE (Total time: ~12.3s)
        # ---------------------------------------------------------
        # Part 1: The Classical Marble (approx 4s)
        self.play(Create(table_line), run_time=1.5)
        self.play(
            FadeIn(marble_group, shift=DOWN),
            run_time=1.5
        )
        self.play(
            Write(pos_label),
            GrowArrow(arrow),
            run_time=1.0
        )
        self.wait(0.5)
        # Part 2: Transformation to Quantum Realm (approx 4s)
        # "But in the very tiny world of atoms..."
        self.play(
            FadeOut(arrow),
            ReplacementTransform(pos_label, quantum_label),
            ReplacementTransform(marble_group, quantum_cloud),
            run_time=3.5
        )
        # Part 3: The Wiggling/Hovering (approx 4.33s)
        # "They act like a magic, fuzzy cloud."
        # We make the cloud breathe and particles jitter slightly
        # Define a simple update function for the jitter
        def jitter_particles(mob, dt):
            for dot in mob:
                # Small random walk
                shift_vec = np.array([
                    np.random.uniform(-0.02, 0.02),
                    np.random.uniform(-0.02, 0.02),
                    0
                ])
                dot.shift(shift_vec)
                # Keep them roughly within bounds relative to center
                dist = np.linalg.norm(dot.get_center() - cloud_glow.get_center())
                if dist > 1.6:
                    dot.move_to(cloud_glow.get_center() + (dot.get_center() - cloud_glow.get_center()) * 0.9)
        cloud_particles.add_updater(jitter_particles)
        self.play(
            quantum_cloud.animate.scale(1.1).set_opacity(0.8),
            run_time=2.0,
            rate_func=there_and_back
        )
        self.wait(2.332)
        # Clean up updater to prevent errors in future scenes
        cloud_particles.remove_updater(jitter_particles)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 12.332
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
