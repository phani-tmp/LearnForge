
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
                # Scene 1: The Physics - Part 1
                # Duration: ~14.324 seconds
                # 1. Setup Camera for 3D view
                self.set_camera_orientation(phi=70 * DEGREES, theta=-30 * DEGREES)
                # 2. Define the Spacetime Fabric (Grid)
                # We create two states: Flat and Curved
                resolution_val = 24
                range_val = 5
                def flat_func(u, v):
                    return np.array([u, v, 0])
                def curved_func(u, v):
                    # Gaussian dip to represent gravity well
                    r_squared = u**2 + v**2
                    depth = -4 * np.exp(-0.3 * r_squared)
                    return np.array([u, v, depth])
                # Create the flat surface first
                spacetime_grid = Surface(
                    flat_func,
                    u_range=[-range_val, range_val],
                    v_range=[-range_val, range_val],
                    resolution=(resolution_val, resolution_val),
                    checkerboard_colors=[BLUE_E, BLUE_D],
                    stroke_color=TEAL,
                    stroke_width=0.5,
                    fill_opacity=0.3
                )
                # Create the target curved surface (hidden initially)
                curved_grid = Surface(
                    curved_func,
                    u_range=[-range_val, range_val],
                    v_range=[-range_val, range_val],
                    resolution=(resolution_val, resolution_val),
                    checkerboard_colors=[BLUE_E, BLUE_D],
                    stroke_color=TEAL,
                    stroke_width=0.5,
                    fill_opacity=0.5
                )
                # 3. The Massive Object (Black Hole)
                mass_object = Sphere(radius=0.8, resolution=(20, 20))
                mass_object.set_color(BLACK)
                mass_object.set_gloss(1.0) # Shiny
                mass_object.move_to(np.array([0, 0, -2])) # Position inside the well
                # 4. The Equation (General Relativity)
                # "G_{mu nu} = 8 pi T_{mu nu}"
                gr_equation = MathTex(r"G_{\mu\nu} = 8\pi T_{\mu\nu}")
                gr_equation.set_color(WHITE)
                gr_equation.scale(0.8)
                # Position equation in 3D space, facing the camera roughly
                gr_equation.rotate(90 * DEGREES, axis=RIGHT)
                gr_equation.rotate(30 * DEGREES, axis=OUT)
                gr_equation.move_to(np.array([4, 3, 1]))
                # --- ANIMATION SEQUENCE ---
                # A. Introduce Flat Space (2s)
                self.play(
                    Create(spacetime_grid),
                    run_time=2,
                    rate_func=smooth
                )
                # B. Warp Space and Introduce Mass (4s)
                # "Massive objects bend the fabric..."
                self.play(
                    Transform(spacetime_grid, curved_grid),
                    FadeIn(mass_object),
                    run_time=4,
                    rate_func=smooth
                )
                # C. Show Equation (2s)
                # "...look at gravity as the curvature of space itself."
                self.play(
                    Write(gr_equation),
                    run_time=2,
                    rate_func=smooth
                )
                # D. Light Particles (Photons) (6s)
                # "...light particles trying to pass but getting pulled..."
                # Photon 1: Passes safely but curves
                photon_safe = Dot3D(radius=0.1, color=YELLOW)
                path_safe = ParametricFunction(
                    lambda t: np.array([t, 2.5 + 0.5 * np.exp(-0.5*t**2), 0]), # Slight bend
                    t_range=[-5, 5],
                    color=YELLOW
                )
                # Photon 2: Gets captured (The "Bottomless pit")
                photon_captured = Dot3D(radius=0.1, color=YELLOW)
                # Spiral path into the hole
                path_captured_func = lambda t: np.array([
                    (4 - t) * np.cos(t), 
                    (4 - t) * np.sin(t) - 1, 
                    -4 * np.exp(-0.3 * ((4-t)**2)) # Match the grid depth roughly
                ])
                # We just calculate points for the MoveAlongPath, not drawing the line itself
                path_captured_curve = ParametricFunction(
                    path_captured_func,
                    t_range=[0, 3.8],
                    color=YELLOW
                )
                photon_safe.move_to(path_safe.get_start())
                photon_captured.move_to(path_captured_curve.get_start())
                # Group for cleaner hierarchy
                photons = VGroup(photon_safe, photon_captured)
                self.add(photons)
                # Animate camera move and photons simultaneously
                # Use move_camera with added_anims instead of animating camera directly in play
                self.move_camera(
                    phi=60 * DEGREES,
                    theta=-10 * DEGREES,
                    added_anims=[
                        MoveAlongPath(photon_safe, path_safe),
                        MoveAlongPath(photon_captured, path_captured_curve)
                    ],
                    run_time=6,
                    rate_func=linear
                )
                # Cleanup: Fade out equation slightly to transition
                self.play(
                    FadeOut(gr_equation),
                    run_time=0.3
                )
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 5
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
