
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
                # Create the room layout (schematic view)
        room_rect = Rectangle(width=7, height=5, color=GREY_C, stroke_width=4)
        sofa_shape = Rectangle(width=2.5, height=1.2, color=BLUE_E, fill_opacity=0.5).set_stroke(BLUE_B, width=2)
        sofa_shape.move_to(DL * 0.5 + DOWN * 1.0 + LEFT * 1.0) # Positioned in bottom left area
        rug_shape = Ellipse(width=2.0, height=1.2, color=RED_E, fill_opacity=0.5).set_stroke(RED_B, width=2)
        rug_shape.move_to(UR * 0.5 + UP * 0.5 + RIGHT * 1.5) # Positioned in top right area
        room_group = VGroup(room_rect, sofa_shape, rug_shape)
        # Create the Schrödinger Equation (The Map)
        # Using Text as per Critical Requirements
        schrodinger_eq = Text(r"i\hbar \frac{\partial}{\partial t}\Psi = \hat{H}\Psi", color=WHITE)
        schrodinger_eq.to_edge(UP)
        # Create the "Cloud of Guesses" (Probability Density Grid)
        grid_points = VGroup()
        for x in range(-3, 4):
            for y in range(-2, 3):
                # Create small faint dots representing the underlying coordinate system/cloud
                d = Dot(point=[x, y, 0], radius=0.04, color=GREY_B, fill_opacity=0.4)
                grid_points.add(d)
        # Create glowing probability circles (Concentrating on Sofa and Rug)
        # High probability on Sofa (Brighter, Teal)
        sofa_glow = VGroup()
        for i in range(5):
            c = Circle(radius=0.2 + i*0.2, color=TEAL_A, stroke_width=2)
            c.set_stroke(opacity=0.8 - i*0.15) # Fading out
            c.move_to(sofa_shape.get_center())
            sofa_glow.add(c)
        # Medium probability on Rug (Dimmer, Maroon)
        rug_glow = VGroup()
        for i in range(4):
            c = Circle(radius=0.2 + i*0.2, color=MAROON_A, stroke_width=2)
            c.set_stroke(opacity=0.6 - i*0.15)
            c.move_to(rug_shape.get_center())
            rug_glow.add(c)
        # The Child (The Particle/Observer)
        child = Dot(radius=0.15, color=YELLOW).move_to(UL * 2 + LEFT * 0.5)
        # ANIMATION SEQUENCE (Total approx 10s)
        # 1. Setup the scene: Room and Equation (approx 2s)
        self.play(
            Create(room_group),
            Write(schrodinger_eq),
            run_time=2.0,
            rate_func=smooth
        )
        # 2. "Cloud of guesses": Show the grid map (approx 2s)
        self.play(
            FadeIn(grid_points),
            run_time=2.0,
            rate_func=linear
        )
        # 3. "Draws a circle around spots": Highlight probabilities (approx 2.5s)
        # Dim the room slightly to emphasize the glow
        self.play(
            room_group.animate.set_stroke(opacity=0.3),
            sofa_shape.animate.set_fill(opacity=0.2),
            rug_shape.animate.set_fill(opacity=0.2),
            FadeIn(sofa_glow),
            FadeIn(rug_glow),
            run_time=2.5,
            rate_func=smooth
        )
        # 4. "Waiting for you": Child appears and moves to the highest probability (approx 3.5s)
        self.play(FadeIn(child), run_time=0.5)
        self.play(
            child.animate.move_to(sofa_shape.get_center()),
            # Subtle pulse of the high probability zone
            sofa_glow.animate.scale(1.1).set_stroke(opacity=1),
            # Fade out the lower probability zone slightly
            rug_glow.animate.set_stroke(opacity=0.2),
            run_time=3.0,
            rate_func=smooth
        )
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 10.052
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
