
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
                # Scene 1: The Physics - Part 3
        # Narration: "Deep at the very center lies the singularity. In this region, all the mass of the black hole is crushed into a single point of infinite density, where the known laws of physics simply break down."
        # 1. Journey through darkness (Tunnel Effect)
        # Create lines radiating from center to simulate moving inward (warp speed effect)
        tunnel_lines = VGroup()
        for i in range(40):
            angle = np.random.uniform(0, TAU)
            dist = np.random.uniform(0.5, 2.5)
            length = np.random.uniform(0.5, 2.0)
            # Start point relative to center
            start_point = np.array([np.cos(angle)*dist, np.sin(angle)*dist, 0])
            # End point further out along the radius
            end_point = np.array([np.cos(angle)*(dist+length), np.sin(angle)*(dist+length), 0])
            line = Line(start_point, end_point, stroke_width=2, color=GREY)
            tunnel_lines.add(line)
        # Animate tunnel lines appearing and moving outward to simulate camera moving inward
        self.play(
            LaggedStart(*[Create(l) for l in tunnel_lines], lag_ratio=0.02),
            run_time=2,
            rate_func=linear
        )
        # Expand lines past the camera while fading out
        self.play(
            tunnel_lines.animate.scale(5).set_opacity(0),
            run_time=2,
            rate_func=linear
        )
        # 2. The Singularity
        # A bright, dense point representing infinite density
        core = Dot(radius=0.08, color=WHITE)
        inner_glow = Circle(radius=0.2, color=WHITE, fill_opacity=0.8, stroke_width=0)
        mid_glow = Circle(radius=0.5, color=BLUE, fill_opacity=0.4, stroke_width=0)
        outer_glow = Circle(radius=1.0, color=TEAL, fill_opacity=0.1, stroke_width=0)
        singularity = VGroup(outer_glow, mid_glow, inner_glow, core).move_to(ORIGIN)
        # Fade in the singularity as if emerging from the deep darkness
        self.play(FadeIn(singularity, scale=0.1), run_time=2)
        # 3. Infinite Density
        # Mathematical representation of infinite density
        density_eq = MathTex(r"\rho \rightarrow \infty", color=YELLOW).scale(1.2)
        density_eq.next_to(singularity, UP, buff=1.5)
        self.play(Write(density_eq), run_time=1)
        self.wait(0.5)
        # Crushing animation: Text gets sucked into the singularity
        self.play(
            density_eq.animate.move_to(ORIGIN).scale(0.01).set_opacity(0),
            run_time=1.5,
            rate_func=smooth
        )
        # 4. Physics Breakdown
        # Define equations representing known laws of physics (GR and QM)
        gr_eq = MathTex(r"R_{\mu \nu} - \frac{1}{2}R g_{\mu \nu} = T_{\mu \nu}", color=BLUE_C).scale(0.9)
        qm_eq = MathTex(r"i \hbar \frac{\partial}{\partial t} \Psi = \hat{H} \Psi", color=GREEN_C).scale(0.9)
        # Position them floating in the space around the singularity
        gr_eq.move_to(4*LEFT + 2*UP)
        qm_eq.move_to(4*RIGHT + 2*DOWN)
        self.play(Write(gr_eq), Write(qm_eq), run_time=1.5)
        # Prepare "broken" debris for the transformation
        # Create random dots to represent shattered mathematical logic
        debris_gr = VGroup(*[
            Dot(radius=0.04, color=BLUE_C).move_to(ORIGIN + np.array([np.random.normal(0, 0.3), np.random.normal(0, 0.3), 0]))
            for _ in range(20)
        ])
        debris_qm = VGroup(*[
            Dot(radius=0.04, color=GREEN_C).move_to(ORIGIN + np.array([np.random.normal(0, 0.3), np.random.normal(0, 0.3), 0]))
            for _ in range(20)
        ])
        # Animate equations drifting towards the center, rotating and shrinking
        self.play(
            gr_eq.animate.move_to(ORIGIN).scale(0.2).rotate(PI/2),
            qm_eq.animate.move_to(ORIGIN).scale(0.2).rotate(-PI/2),
            run_time=2.5,
            rate_func=smooth
        )
        # The "Break Down" Moment: Transform equations into scattered debris
        self.play(
            ReplacementTransform(gr_eq, debris_gr),
            ReplacementTransform(qm_eq, debris_qm),
            run_time=0.1
        )
        # Scatter the debris into nothingness
        self.play(
            debris_gr.animate.scale(3).set_opacity(0),
            debris_qm.animate.scale(3).set_opacity(0),
            run_time=1.5,
            rate_func=linear
        )
        self.wait(1)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 11.972
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
