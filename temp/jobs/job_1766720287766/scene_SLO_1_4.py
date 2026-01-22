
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
                # 1. Setup Objects
        # The Wave: Represented as concentric circles (ripples) spreading out
        # Using BLUE and TEAL to represent the "water" aspect
        ripples = VGroup()
        for i in range(1, 6):
            circle = Circle(radius=0.5 * i, color=BLUE_B, stroke_width=4 - (i * 0.5))
            circle.set_opacity(1 - (i * 0.15)) # Fade out towards edges
            ripples.add(circle)
        # Mathematical label for the wave function (Requirement: Use MathTex)
        wave_label = MathTex(r"\Psi_{\text{spread}}", color=BLUE).next_to(ripples, UP)
        wave_group = VGroup(ripples, wave_label)
        # The Particle: A glowing dot
        core_particle = Dot(radius=0.15, color=YELLOW)
        glow = Circle(radius=0.4, color=YELLOW, stroke_width=0, fill_opacity=0.3)
        particle = VGroup(core_particle, glow).move_to(ORIGIN)
        # The Net: Geometric construction
        # Handle
        handle = Line(start=RIGHT * 3 + UP * 2, end=RIGHT * 1.5 + UP * 1, color=ORANGE, stroke_width=6)
        # Hoop
        hoop = Ellipse(width=1.0, height=1.5, color=GREY_A, stroke_width=4).move_to(handle.get_end()).rotate(PI/4)
        # Mesh (Simple grid lines clipped to hoop area roughly)
        mesh_lines = VGroup()
        for x in range(-2, 3):
            l = Line(UP*0.5, DOWN*0.5, color=WHITE, stroke_opacity=0.3).move_to(hoop.get_center()).shift(RIGHT*x*0.15).rotate(PI/4)
            mesh_lines.add(l)
        for y in range(-2, 3):
            l = Line(LEFT*0.4, RIGHT*0.4, color=WHITE, stroke_opacity=0.3).move_to(hoop.get_center()).shift(UP*y*0.2).rotate(PI/4)
            mesh_lines.add(l)
        # "Cartoon Hand": A simple rounded rectangle holding the handle
        hand = RoundedRectangle(corner_radius=0.2, height=0.6, width=0.8, color=MAROON, fill_opacity=1)
        hand.move_to(handle.get_start())
        butterfly_net = VGroup(handle, hoop, mesh_lines, hand)
        # 2. Animation Sequence (Total approx 8.7s)
        # Phase 1: Wave Spreading (0s - 3.5s)
        # Animate the ripples pulsing/expanding
        self.play(
            FadeIn(wave_group, run_time=1),
        )
        # Simulate spreading by scaling up and fading stroke
        self.play(
            ripples.animate.scale(1.5).set_stroke(opacity=0.5),
            rate_func=linear,
            run_time=2.5
        )
        # Phase 2: The Net Approaches (3.5s - 5.5s)
        # Move net from Top-Right towards Center
        butterfly_net.move_to(RIGHT * 4 + UP * 2) # Start off screen slightly
        self.play(
            butterfly_net.animate.move_to(RIGHT * 0.5 + UP * 0.5),
            run_time=2.0,
            rate_func=smooth
        )
        # Phase 3: The Catch / Collapse (5.5s - 6.5s)
        # The moment the net touches the center, wave collapses to particle
        # Flash effect to emphasize the "snap"
        self.play(
            ReplacementTransform(wave_group, particle),
            Flash(ORIGIN, color=YELLOW, line_length=0.5, num_lines=12),
            butterfly_net.animate.shift(LEFT * 0.5 + DOWN * 0.5), # Final catch movement
            run_time=0.5,
            rate_func=smooth
        )
        # Phase 4: Conclusion / Hold (6.5s - 8.756s)
        # Show the particle inside the net
        # Add a final label for the collapsed state
        final_label = MathTex(r"|\Psi|^2 = 1", color=YELLOW).next_to(particle, DOWN)
        self.play(
            Write(final_label),
            run_time=1.5
        )
        self.wait(0.756)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 8.756
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
