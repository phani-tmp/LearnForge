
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
                # Scene 6: Acids Reacting with Carbonates (CO2) and Safety with Metal Vessels - Part 2
        # Focus: Copper reacting with acid (corrosion) vs Tin coating protection.
        # 1. Setup the Copper Surface (Rectangle)
        copper_surface = Rectangle(width=8, height=1.5, fill_opacity=1, color=RED_E).shift(DOWN * 2)
        copper_label = MathTex(r"Cu", color=WHITE).move_to(copper_surface)
        copper_group = VGroup(copper_surface, copper_label)
        # 2. Create Acid Particles (H+ ions)
        # Create a VGroup of small circles representing acid particles
        acid_particles = VGroup()
        for i in range(20):
            particle = Circle(radius=0.15, color=YELLOW, fill_opacity=0.8)
            # Randomize start positions at the top
            x_pos = np.random.uniform(-3.5, 3.5)
            y_pos = np.random.uniform(2.5, 4.0)
            particle.move_to(RIGHT * x_pos + UP * y_pos)
            acid_particles.add(particle)
        acid_label = MathTex(r"H^+ \text{ (Acid)}", color=YELLOW).to_edge(UP)
        # ANIMATION SEQUENCE
        # Part 1: The Reaction (Copper + Acid) [Approx 0s - 7s]
        self.play(
            FadeIn(copper_group),
            Write(acid_label),
            run_time=1.5
        )
        # Animate acids falling onto the copper surface
        self.play(
            FadeIn(acid_particles),
            run_time=0.5
        )
        # Move particles down to the surface with linear motion
        self.play(
            acid_particles.animate.arrange(RIGHT, buff=0.1).move_to(copper_surface.get_top() + DOWN*0.2),
            run_time=2.5,
            rate_func=linear
        )
        # Reaction: Surface turns Blue-Green (Teal) and particles disappear into the surface
        # Representing formation of Copper salts (Verdigris)
        corroded_color = TEAL
        toxic_label = MathTex(r"\text{Toxic Salts}", color=TEAL).move_to(copper_surface)
        self.play(
            copper_surface.animate.set_color(corroded_color),
            FadeOut(acid_particles), # Absorbed/Reacted
            ReplacementTransform(copper_label, toxic_label),
            run_time=2.5,
            rate_func=smooth
        )
        self.wait(0.5)
        # Part 2: The Solution (Tin Coating) [Approx 7s - 15.3s]
        # Clear the corroded scene
        self.play(
            FadeOut(copper_group),
            FadeOut(toxic_label),
            FadeOut(acid_label),
            run_time=1
        )
        # Setup New Copper Vessel
        new_copper = Rectangle(width=8, height=1.5, fill_opacity=1, color=RED_E).shift(DOWN * 2)
        new_copper_label = MathTex(r"Cu", color=WHITE).move_to(new_copper)
        # Setup Tin Layer (Thin Grey/Silver layer on top)
        tin_layer = Rectangle(width=8, height=0.2, fill_opacity=1, color=GREY_B).next_to(new_copper, UP, buff=0)
        tin_label = MathTex(r"Sn \text{ (Tin Coating)}", color=GREY_B).next_to(tin_layer, UP)
        # Group for the protected vessel
        protected_vessel = VGroup(new_copper, new_copper_label, tin_layer)
        # New Acid Particles for the second test
        new_acids = VGroup()
        for i in range(20):
            p = Circle(radius=0.15, color=YELLOW, fill_opacity=0.8)
            x_pos = np.random.uniform(-3.5, 3.5)
            y_pos = np.random.uniform(2.5, 4.0)
            p.move_to(RIGHT * x_pos + UP * y_pos)
            new_acids.add(p)
        # Show the protected vessel
        self.play(
            FadeIn(new_copper),
            Write(new_copper_label),
            run_time=1
        )
        # Apply the Tin Coating
        self.play(
            Create(tin_layer),
            Write(tin_label),
            run_time=1.5
        )
        # Acids attack again
        self.play(
            FadeIn(new_acids),
            new_acids.animate.move_to(tin_layer.get_top()),
            run_time=2.5,
            rate_func=linear
        )
        # Result: No color change on the copper. The Tin protects it.
        # We emphasize safety with a checkmark.
        safety_check = MathTex(r"\checkmark \text{ Safe}", color=GREEN).scale(1.5).move_to(UP * 0.5)
        self.play(
            Write(safety_check),
            # Slight bounce of acids to show barrier
            new_acids.animate.shift(UP * 0.5),
            run_time=1.5,
            rate_func=smooth
        )
        self.wait(1)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 15.308
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
