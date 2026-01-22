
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
                # ==========================================
        # SCENE SETUP
        # ==========================================
        # Theme colors
        RIPPLE_COLOR = BLUE
        GLOW_COLOR = TEAL
        SPARKLE_COLOR = YELLOW
        MARBLE_COLOR = YELLOW
        HAND_COLOR = WHITE
        # ==========================================
        # 1. THE RIPPLE (Wave Packet)
        # Narration: "So, unlike the marble that is in one spot..."
        # "...the tiny thing is hiding inside the whole ripple."
        # ==========================================
        # Define the wave function: dampened sine wave
        # f(x) = A * exp(-x^2/sigma) * sin(kx)
        def wave_func(x):
            return 0.8 * np.exp(-0.3 * x**2) * np.sin(8 * x)
        # Create the main wave line
        wave = FunctionGraph(
            wave_func,
            x_range=[-5, 5],
            color=RIPPLE_COLOR,
            stroke_width=4
        )
        # Create a glow effect (thicker, transparent copy)
        wave_glow = wave.copy().set_stroke(color=GLOW_COLOR, width=12, opacity=0.3)
        wave_group = VGroup(wave_glow, wave)
        # Animate appearance
        self.play(
            Create(wave),
            FadeIn(wave_glow),
            run_time=2,
            rate_func=smooth
        )
        # "Breathing" animation to show it's active/wiggling
        self.play(
            wave_group.animate.scale(1.1).set_color(TEAL_B),
            rate_func=linear,
            run_time=1.5
        )
        # ==========================================
        # 2. SPARKLES (Probability/Everywhere)
        # Narration: "It is sort of everywhere at once, floating in the wiggle..."
        # ==========================================
        # Generate sparkles (dots) distributed normally around the center
        # This visualizes the electron probability cloud
        sparkles = VGroup()
        for _ in range(40):
            # Random position weighted towards center (Gaussian)
            x_pos = np.random.normal(0, 1.2)
            # Y position constrained by wave envelope approximation
            y_envelope = 1.0 * np.exp(-0.3 * x_pos**2)
            y_pos = np.random.uniform(-y_envelope, y_envelope)
            dot = Dot(point=[x_pos, y_pos, 0], radius=0.06, color=SPARKLE_COLOR)
            dot.set_opacity(np.random.uniform(0.6, 1.0))
            sparkles.add(dot)
        # Animate sparkles fading in randomly
        self.play(
            FadeIn(sparkles, lag_ratio=0.1),
            wave_group.animate.set_opacity(0.7), # Dim wave slightly
            run_time=2.5,
            rate_func=linear
        )
        # ==========================================
        # 3. THE HAND (Measurement)
        # Narration: "...until you finally catch it."
        # ==========================================
        # Create a stylized geometric "gripper" or cupped hands
        # Using Arcs to represent the 'C' shape of hands
        left_hand = Arc(
            radius=1.5, 
            start_angle=PI/2, 
            angle=PI, 
            color=HAND_COLOR, 
            stroke_width=8
        ).move_to(LEFT * 4)
        right_hand = Arc(
            radius=1.5, 
            start_angle=-PI/2, 
            angle=PI, 
            color=HAND_COLOR, 
            stroke_width=8
        ).move_to(RIGHT * 4)
        hands = VGroup(left_hand, right_hand)
        # Hands appear
        self.play(FadeIn(hands), run_time=1.0)
        # Hands move inward to grab the ripple
        self.play(
            left_hand.animate.move_to(LEFT * 1.0),
            right_hand.animate.move_to(RIGHT * 1.0),
            run_time=1.5,
            rate_func=smooth
        )
        # ==========================================
        # 4. THE COLLAPSE (Wave function collapse)
        # ==========================================
        # The final particle state
        marble = Circle(
            radius=0.3, 
            color=MARBLE_COLOR, 
            fill_opacity=1, 
            fill_color=MARBLE_COLOR
        ).set_stroke(color=WHITE, width=2)
        # Group everything that needs to disappear/transform
        quantum_stuff = VGroup(wave_group, sparkles)
        # The Snap:
        # 1. Quantum stuff transforms into the marble
        # 2. Hands close tight around the marble
        # 3. A flash emphasizes the collapse
        self.play(
            ReplacementTransform(quantum_stuff, marble),
            left_hand.animate.next_to(marble, LEFT, buff=0.1),
            right_hand.animate.next_to(marble, RIGHT, buff=0.1),
            Flash(marble, color=WHITE, line_length=0.6, num_lines=12),
            run_time=0.6,
            rate_func=smooth
        )
        # Hold for final narration beat
        self.wait(2.32)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 11.42
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
