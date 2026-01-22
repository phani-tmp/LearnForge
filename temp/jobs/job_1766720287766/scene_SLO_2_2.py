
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
                # Scene 2: The Game of Guessing Where the Particle Is - Part 2
        # Duration: ~13.364 seconds
        # 1. Setup the Schrödinger Equation
        schrodinger_eq = MathTex(
            r"i\hbar \frac{\partial}{\partial t}\Psi = \hat{H}\Psi",
            color=BLUE_A
        ).to_edge(UP)
        # 2. Define the Room (Abstract boundary)
        # Just a container, very faint, to define the space
        room_border = Rectangle(height=6, width=10, color=WHITE, stroke_opacity=0.2)
        # 3. Generate Probability Clouds (The "Fog")
        # We create two VGroups of dots to simulate volumetric fog
        # Zone 1: Under the Bed (Bottom Left - High Probability)
        # Dense, bright, blue/teal
        bed_cloud = VGroup()
        for i in range(150):
            # Random position concentrated around DL
            # Using numpy for distribution (standard in Manim)
            radius = np.random.uniform(0, 1.8)
            angle = np.random.uniform(0, TAU)
            # squish y to make it look like it's on the floor/under bed
            offset = np.array([
                radius * np.cos(angle), 
                radius * np.sin(angle) * 0.6, 
                0
            ])
            pos = DL * 1.5 + offset + RIGHT * 1.0  # Shifted slightly right of corner
            opacity = np.random.uniform(0.4, 0.8)
            size = np.random.uniform(0.1, 0.35)
            dot = Dot(point=pos, radius=size, color=TEAL)
            dot.set_opacity(opacity)
            bed_cloud.add(dot)
        # Add a glow layer to bed cloud
        bed_glow = Dot(point=DL*1.5 + RIGHT*1.0, radius=2.5, color=BLUE).set_opacity(0.15)
        # Zone 2: Near the Door (Top Right - Low Probability)
        # Sparse, faint, grey/blue
        door_cloud = VGroup()
        for i in range(40):
            radius = np.random.uniform(0, 1.5)
            angle = np.random.uniform(0, TAU)
            offset = np.array([
                radius * np.cos(angle), 
                radius * np.sin(angle), 
                0
            ])
            pos = UR * 1.5 + offset + LEFT * 1.0 # Shifted slightly left of corner
            opacity = np.random.uniform(0.1, 0.3)
            size = np.random.uniform(0.05, 0.2)
            dot = Dot(point=pos, radius=size, color=BLUE_E)
            dot.set_opacity(opacity)
            door_cloud.add(dot)
        # Labels
        label_high = MathTex(r"\text{High Probability}", color=TEAL).next_to(bed_cloud, UP)
        label_low = MathTex(r"\text{Low Probability}", color=GREY_B).next_to(door_cloud, DOWN)
        # --------------------------
        # ANIMATION SEQUENCE
        # --------------------------
        # Time: 0s - 3s
        # Narration: "Instead of pointing to one spot, the Schrödinger equation draws a glowing cloud."
        self.play(
            Write(schrodinger_eq, run_time=2, rate_func=smooth),
            FadeIn(room_border, run_time=2)
        )
        self.wait(1)
        # Time: 3s - 8s
        # Narration: "A thick, bright cloud means the marble is likely hiding there."
        # Animate the dense cloud appearing as if drawn by the math
        self.play(
            FadeIn(bed_glow, run_time=2),
            FadeIn(bed_cloud, lag_ratio=0.1, run_time=3, rate_func=linear),
            Write(label_high, run_time=1)
        )
        # Time: 8s - 13.364s
        # Narration: "A thin, faint cloud means it is probably not there."
        self.play(
            FadeIn(door_cloud, lag_ratio=0.1, run_time=3, rate_func=linear),
            Write(label_low, run_time=1)
        )
        # Subtle breathing effect for the clouds to make them look alive
        self.play(
            bed_cloud.animate.scale(1.05),
            door_cloud.animate.scale(0.95),
            rate_func=lambda t: np.sin(t * PI), # Sine wave wiggle
            run_time=2
        )
        self.wait(0.364)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 13.364
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
