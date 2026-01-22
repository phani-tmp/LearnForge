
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
        # Create a ValueTracker for the wave phase animation
        phase_tracker = ValueTracker(0)
        # 1. The Particle (Little Dot)
        particle = Dot(point=ORIGIN, radius=0.15, color=YELLOW)
        particle.set_glow_factor(0.5)
        # Narration: "So, particles aren't just little dots sitting still."
        self.play(FadeIn(particle, scale=0.5), run_time=1.0)
        self.wait(0.5)
        # 2. Transform to Wave
        # Define the single wave function
        def get_single_wave():
            return FunctionGraph(
                lambda x: 0.8 * np.sin(x - phase_tracker.get_value()),
                x_range=[-8, 8],
                color=BLUE
            )
        single_wave = always_redraw(get_single_wave)
        self.play(ReplacementTransform(particle, single_wave), run_time=1.5)
        # Narration: "They are like a dancing ocean..."
        # Animate the phase to make it "dance"
        self.play(
            phase_tracker.animate.set_value(2 * PI),
            run_time=2.0,
            rate_func=linear
        )
        # 3. The Universe as a Connected Ocean
        # Create a VGroup of waves to represent the field/ocean
        ocean_waves = VGroup()
        colors = [TEAL_D, TEAL, BLUE, BLUE_D, DARK_BLUE]
        # We need to stop the always_redraw on the single wave to group it, 
        # or simpler: create a new group that mimics the ocean and transform into it.
        # Let's create a static representation for the transformation target, 
        # then animate that group.
        # Create 7 stacked waves
        for i in range(-3, 4):
            w = FunctionGraph(
                lambda x: 0.4 * np.sin(x + i), # Slight offset for variety
                x_range=[-8, 8],
                color=colors[abs(i) % len(colors)]
            )
            w.shift(UP * i * 0.8)
            ocean_waves.add(w)
        # Narration: "...that is everywhere at once."
        # Zoom out effect: Scale down the single wave and fade in the rest
        self.play(
            ReplacementTransform(single_wave, ocean_waves[3]), # Transform center to center
            FadeIn(VGroup(*[ocean_waves[i] for i in range(7) if i != 3])), # Fade in others
            run_time=2.0
        )
        # Animate the whole ocean slightly
        # We use a simplified animation here to save rendering resources while maintaining the effect
        self.play(
            ocean_waves.animate.shift(LEFT * 0.5).set_opacity(0.7),
            run_time=1.5,
            rate_func=smooth
        )
        # 4. The Equation
        # Narration: "This equation helps us guess where the dance will happen next."
        equation = Text(
            r"i\hbar \frac{\partial}{\partial t}\Psi(x,t) = \hat{H}\Psi(x,t)",
            font_size=48
        )
        equation.set_color_by_gradient(YELLOW, WHITE)
        equation.add_background_rectangle(color=BLACK, opacity=0.8, buff=0.2)
        self.play(
            Write(equation),
            run_time=1.5
        )
        self.wait(0.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 10.436
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
