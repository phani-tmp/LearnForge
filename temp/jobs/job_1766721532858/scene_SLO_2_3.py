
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
                # Scene 2: Black Holes - Part 3
        # Duration: ~11.54 seconds
        # Setup 3D Scene
        self.set_camera_orientation(phi=70 * DEGREES, theta=-30 * DEGREES, zoom=0.6)
        # 1. Create the Spacetime Funnel (Gravity Well)
        # Using a logarithmic-like curve to simulate the steep drop of spacetime
        funnel = Surface(
            lambda u, v: np.array([
                u * np.cos(v),
                u * np.sin(v),
                -2 * np.log(u + 0.01) + 1  # Depth function
            ]),
            u_range=[0.1, 4.0],
            v_range=[0, TAU],
            resolution=(24, 48)
        )
        # Style the funnel (Grid lines)
        funnel.set_style(
            fill_opacity=0.2,
            fill_color=BLUE_E,
            stroke_color=TEAL,
            stroke_width=1.0
        )
        # 2. The Singularity (Infinite Point)
        # Located at the bottom of the funnel
        bottom_depth = -2 * np.log(0.1 + 0.01) + 1
        singularity = Dot3D(point=[0, 0, bottom_depth], radius=0.15, color=WHITE)
        glow = Dot3D(point=[0, 0, bottom_depth], radius=0.4, color=WHITE).set_opacity(0.3)
        singularity_group = VGroup(singularity, glow)
        # 3. Text and Math Labels (Fixed in Frame)
        label_singularity = Text("Singularity", font_size=36, color=YELLOW).to_edge(UP)
        label_singularity.fix_in_frame() # Keeps text 2D overlay on 3D scene
        # Equations for infinite density and curvature
        eq_density = MathTex(r"\rho \to \infty", color=WHITE).next_to(label_singularity, DOWN, buff=0.5)
        eq_curvature = MathTex(r"R_{\mu\nu\sigma\rho} \to \infty", color=WHITE).next_to(eq_density, DOWN, buff=0.3)
        # Group math and fix in frame
        math_group = VGroup(eq_density, eq_curvature)
        math_group.fix_in_frame()
        # --- ANIMATION SEQUENCE ---
        # Phase 1: Materialize the Grid (2.5s)
        self.play(
            Create(funnel),
            run_time=2.5,
            rate_func=smooth
        )
        # Phase 2: Dive Camera & Show Singularity (3.5s)
        # Move camera to look down into the funnel while zooming in
        self.move_camera(
            phi=45 * DEGREES,
            theta=-10 * DEGREES,
            zoom=1.2,
            run_time=3.5,
            added_anims=[
                FadeIn(singularity_group, scale=0.5),
                Flash(singularity, color=WHITE, line_length=0.5, num_lines=12)
            ]
        )
        # Phase 3: Text Explanations (2.5s)
        self.play(
            Write(label_singularity),
            run_time=1.5
        )
        self.play(
            Write(math_group),
            run_time=1.0
        )
        # Phase 4: Final Ambient Rotation (3.0s)
        # Slowly rotate to emphasize depth
        self.begin_ambient_camera_rotation(rate=0.1)
        self.wait(3.04)
        self.stop_ambient_camera_rotation()
        # Cleanup
        self.play(
            FadeOut(funnel),
            FadeOut(singularity_group),
            FadeOut(label_singularity),
            FadeOut(math_group),
            run_time=1.0
        )
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 11.54
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
