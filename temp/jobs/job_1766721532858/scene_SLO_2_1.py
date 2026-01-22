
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
                # --- CONFIGURATION ---
        # Total duration target: ~11.7 seconds
        # --- ASSETS: STARFIELD ---
        # Create a dense starfield background
        stars = VGroup()
        for _ in range(200):
            x = random.uniform(-7, 7)
            y = random.uniform(-4, 4)
            opacity = random.uniform(0.2, 0.8)
            size = random.uniform(0.02, 0.05)
            star = Dot(point=[x, y, 0], radius=size, color=WHITE, fill_opacity=opacity)
            stars.add(star)
        # --- ASSETS: BLACK HOLE ---
        # The Event Horizon (Absolute Black)
        bh_radius = 1.2
        black_hole = Circle(radius=bh_radius, color=BLACK, fill_opacity=1)
        # A faint accretion/photon ring to define the edge against the dark background
        # Using a gradient of opacity to make it look like a glowing ring
        accretion_disk = Annulus(
            inner_radius=bh_radius, 
            outer_radius=bh_radius + 0.3, 
            color=TEAL, 
            fill_opacity=0.3, 
            stroke_width=0
        )
        # Group for the void
        void_group = VGroup(accretion_disk, black_hole)
        # --- ANIMATION PART 1: SETUP (0s - 2.5s) ---
        # Fade in stars and the void
        self.play(
            FadeIn(stars, run_time=2, rate_func=linear),
            FadeIn(void_group, run_time=2.5, rate_func=smooth),
        )
        # --- ASSETS: LIGHT RAYS (GRAVITATIONAL LENSING) ---
        # We simulate light rays bending around the mass
        light_rays = VGroup()
        photons = VGroup()
        # Define 5 paths
        # Path 0: Center (Captured)
        # Path 1, 2: Close (Strong bend)
        # Path 3, 4: Far (Slight bend)
        start_x = -7
        end_x = 7
        # Ray definitions: (start_y, control_point, end_y, color)
        ray_data = [
            (2.5, 2.0, 2.5, YELLOW),   # Top Far
            (1.5, 0.5, 1.5, GOLD),     # Top Close (Bends down)
            (0, 0, 0, RED),            # Center (Captured)
            (-1.5, -0.5, -1.5, GOLD),  # Bottom Close (Bends up)
            (-2.5, -2.0, -2.5, YELLOW) # Bottom Far
        ]
        paths = VGroup()
        for y_start, y_mid, y_end, col in ray_data:
            if y_start == 0:
                # Center ray goes straight into the hole and stops
                path = Line(start=[start_x, 0, 0], end=[0, 0, 0])
            else:
                # Bending rays using CubicBezier for smooth "lensing" look
                # The control points pull the line towards the center (y=0)
                p0 = [start_x, y_start, 0]
                p1 = [-2, y_start, 0] # Approach straight
                p2 = [0, y_mid, 0]    # Dip towards center at x=0
                p3 = [2, y_end, 0]    # Exit
                p4 = [end_x, y_end, 0]
                # Combine curves for smooth entry and exit
                path = CubicBezier(p0, p1, p2, p3)
                # Extend to right edge
                extension = Line(p3, p4)
                path = VGroup(path, extension)
            paths.add(path)
        # --- ANIMATION PART 2: LIGHT MOVEMENT (2.5s - 7.5s) ---
        # Create photons moving along these paths
        photon_anims = []
        for i, path in enumerate(paths):
            photon = Dot(radius=0.08, color=ray_data[i][3])
            photons.add(photon)
            # If it's the center ray (index 2), it gets swallowed
            if i == 2:
                anim = MoveAlongPath(photon, path, run_time=2.5, rate_func=linear)
                # Add a "disappear" animation at the end
                anim = Successession(
                    anim, 
                    FadeOut(photon, run_time=0.1)
                )
            else:
                # Since path is a VGroup of Bezier+Line, we need to handle it carefully.
                # For simplicity in this snippet, we treat the Bezier as the main visual path
                # or trace the VGroup.
                # To ensure robustness with VGroup paths:
                anim = MoveAlongPath(photon, path, run_time=5, rate_func=linear)
            photon_anims.append(anim)
        # Narration synchronization: "light... can escape"
        self.play(
            *photon_anims
        )
        # --- ASSETS: TEXT & MATH (7.5s - 11.7s) ---
        # Definition Text
        text_def = Tex(r"Region of spacetime where\\gravity prevents escape.", font_size=36)
        text_def.to_edge(UP)
        # Schwarzschild Radius Equation (The math behind the black hole)
        math_eq = MathTex(r"R_s = \frac{2GM}{c^2}", font_size=48, color=BLUE)
        math_eq.next_to(black_hole, DOWN, buff=0.5)
        # Label for Event Horizon
        label_arrow = Arrow(start=DL + LEFT, end=black_hole.get_left(), color=GREY)
        label_text = Tex("Event Horizon", font_size=28, color=GREY).next_to(label_arrow, LEFT)
        # Animate Text appearance
        self.play(
            Write(text_def, run_time=1.5),
            Create(label_arrow),
            Write(label_text)
        )
        self.play(
            Write(math_eq, run_time=1.5),
            # Pulse the accretion disk to emphasize the "gravity"
            accretion_disk.animate(rate_func=linear).set_fill(opacity=0.5)
        )
        # Hold for remaining time to match ~11.7s total
        self.wait(1.2)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 11.708
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
