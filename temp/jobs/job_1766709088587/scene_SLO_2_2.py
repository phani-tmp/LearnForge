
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
        # Create the floor for context
        floor = Line(start=DL * 3 + LEFT * 3, end=DR * 3 + RIGHT * 3, color=GREY)
        # Step 1: The Symbol
        # Using Text as per Critical Requirements
        psi_symbol = Text(r"\Psi", color=YELLOW).scale(3.5)
        psi_symbol.move_to(UP * 0.5)
        self.play(
            Create(floor),
            Write(psi_symbol),
            run_time=2.0
        )
        # Step 2: The Cloud Generation
        # Create a probabilistic cloud using dots with Gaussian distribution
        cloud_group = VGroup()
        np.random.seed(42) # For reproducibility
        for _ in range(250):
            # Gaussian distribution for "denser in some spots"
            x = np.random.normal(0, 1.5)
            y = np.random.normal(0, 1.0)
            # Clamp values to keep it somewhat contained
            if x > 3 or x < -3: continue
            if y > 2 or y < -2: continue
            # Create dot
            opacity_val = max(0.2, 1 - (np.sqrt(x**2 + y**2) / 3)) # Fades at edges
            dot = Dot(point=[x, y, 0], radius=0.08, color=BLUE)
            dot.set_opacity(opacity_val)
            # Randomly tint some dots TEAL or GREEN for texture
            if np.random.random() > 0.7:
                dot.set_color(TEAL)
            cloud_group.add(dot)
        cloud_group.move_to(UP * 0.5)
        # Step 3: The Morph
        # Psi turns into the probability cloud
        self.play(
            ReplacementTransform(psi_symbol, cloud_group),
            run_time=3.0
        )
        # Step 4: Question Marks inside the cloud
        q_marks = VGroup()
        q_positions = [ORIGIN, UP * 0.8, LEFT * 1.2, RIGHT * 0.9, DL * 0.5]
        for pos in q_positions:
            q = Text("?", color=WHITE).scale(0.7)
            q.move_to(cloud_group.get_center() + pos)
            q_marks.add(q)
        self.play(
            FadeIn(q_marks, shift=UP * 0.2),
            run_time=1.5
        )
        # Step 5: Hovering Animation
        # The cloud and questions float gently
        full_system = VGroup(cloud_group, q_marks)
        self.play(
            full_system.animate.shift(UP * 0.4),
            run_time=3.0,
            rate_func=there_and_back
        )
        self.wait(2.088) # Pad to exact 11.588s total
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 11.588
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
