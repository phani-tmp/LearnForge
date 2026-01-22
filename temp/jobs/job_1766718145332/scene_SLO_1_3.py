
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
                # SCENE 1: Tiny Things Move Like Wobbly Waves - Part 3
        # Narration: "Because it is a wave, it is not in just one spot. It is a fuzzy cloud of 'maybe.'
        # The Schrödinger equation is just the rule that describes how this wobbly wave moves."
        # 1. Create the "Fuzzy Cloud" (Probability Density)
        # We generate a cluster of semi-transparent dots to simulate a volumetric cloud
        cloud_group = VGroup()
        for _ in range(200):
            # Generate Gaussian distributed positions for the "cloud" look
            x_pos = np.random.normal(0, 1.2)
            y_pos = np.random.normal(0, 1.2)
            # Calculate opacity based on distance from center (fading edges)
            dist = np.sqrt(x_pos**2 + y_pos**2)
            opacity = max(0, 0.8 - dist/3.0)
            if opacity > 0:
                dot = Dot(point=[x_pos, y_pos, 0], radius=0.08, color=TEAL)
                dot.set_opacity(opacity)
                cloud_group.add(dot)
        # 2. Text Elements
        q_mark = Text("?", font_size=60, color=YELLOW)
        title_text = Text("Schrödinger Equation", font_size=40, color=WHITE).to_edge(UP)
        # 3. The Equation (Using MathTex as required)
        # Time-dependent Schrödinger Equation
        schrodinger_eq = MathTex(
            r"i\hbar \frac{\partial}{\partial t}\Psi = \hat{H}\Psi",
            color=BLUE_B
        ).scale(1.5).next_to(title_text, DOWN, buff=0.5)
        # --- ANIMATION SEQUENCE (approx 11.2s) ---
        # Section 1: The Cloud Forms (0s - 3.5s)
        # "Because it is a wave, it is not in just one spot."
        self.play(
            FadeIn(cloud_group, lag_ratio=0.05, run_time=3.5, rate_func=linear)
        )
        # Section 2: The "Maybe" (3.5s - 7.0s)
        # "It is a fuzzy cloud of 'maybe.'"
        # Flash question marks at random spots within the cloud to symbolize uncertainty
        positions = [UP*0.5 + RIGHT*0.5, DOWN*0.6 + LEFT*0.3, UP*0.4 + LEFT*0.5]
        # First question mark + Cloud expands slightly (breathing effect)
        self.play(
            FadeIn(q_mark.move_to(positions[0]), run_time=0.5),
            cloud_group.animate.scale(1.05).set_rate_func(smooth),
            run_time=1.0
        )
        # Move question mark + Cloud contracts
        self.play(
            FadeOut(q_mark, run_time=0.2),
            FadeIn(q_mark.copy().move_to(positions[1]), run_time=0.3),
            cloud_group.animate.scale(0.95).set_rate_func(smooth),
            run_time=1.0
        )
        # Move question mark again + Cloud expands
        self.play(
            FadeOut(q_mark, run_time=0.2),
            FadeIn(q_mark.copy().move_to(positions[2]), run_time=0.3),
            cloud_group.animate.scale(1.05).set_rate_func(smooth),
            run_time=1.0
        )
        # Clear question mark
        self.play(FadeOut(q_mark), run_time=0.5)
        # Section 3: The Equation (7.0s - 11.276s)
        # "The Schrödinger equation is just the rule that describes how this wobbly wave moves."
        # Shift cloud down to make room for the math
        self.play(
            cloud_group.animate.shift(DOWN * 1.5).scale(0.8),
            Write(title_text, run_time=1.5),
            run_time=1.5
        )
        # Reveal the equation
        self.play(
            Write(schrodinger_eq, run_time=2.0),
            # Add a subtle wiggle to the cloud to show it's still dynamic
            cloud_group.animate.shift(RIGHT * 0.1 + UP * 0.1).set_rate_func(smooth),
        )
        self.wait(0.776)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 11.276
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
