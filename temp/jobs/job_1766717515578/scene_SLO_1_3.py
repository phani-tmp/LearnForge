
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
                # 1. Setup Trackers for the Wave Function
        # mu: Controls the horizontal position (movement)
        mu = ValueTracker(-3)
        # sigma: Controls the width (spreading)
        sigma = ValueTracker(0.4)
        # t: Controls the phase (wiggling)
        t = ValueTracker(0)
        # 2. Setup Coordinate System
        axes = Axes(
            x_range=[-5, 5, 1],
            y_range=[-2.5, 2.5, 1],
            x_length=10,
            y_length=6,
            axis_config={"include_tip": True, "color": GREY},
        ).add_coordinates()
        # Labels for axes (Using Text as required)
        labels = axes.get_axis_labels(
            x_label=Text("x"), 
            y_label=Text(r"\Psi")
        )
        # 3. Define the Wave Function and Envelope
        # We use always_redraw to update the shapes frame-by-frame based on trackers
        # The Envelope (Gaussian) - Visualizes the "Spread" magnitude
        envelope = always_redraw(lambda: axes.plot(
            lambda x: 1.5 * np.exp(-((x - mu.get_value())**2) / (2 * sigma.get_value()**2)),
            color=TEAL,
            stroke_width=2,
            stroke_opacity=0.5
        ))
        # The Wave (Gaussian * Cosine) - Visualizes the "Wiggle" and "Dance"
        wave = always_redraw(lambda: axes.plot(
            lambda x: 1.5 * np.exp(-((x - mu.get_value())**2) / (2 * sigma.get_value()**2)) * 
                      np.cos(6 * x - t.get_value() * 5),
            color=BLUE,
            stroke_width=4
        ))
        # 4. Math Symbols
        # Symbols to float around: Psi, i*hbar, partial derivative
        sym_psi = Text(r"\Psi").set_color(YELLOW).scale(1.2)
        sym_hbar = Text(r"i\hbar").set_color(PURPLE).scale(1)
        sym_dt = Text(r"\frac{\partial}{\partial t}").set_color(RED).scale(0.8)
        # Initial positions for symbols
        sym_psi.move_to(axes.c2p(-3, 1.5))
        sym_hbar.move_to(axes.c2p(-4, -1.5))
        sym_dt.move_to(axes.c2p(-2, -1.5))
        symbols_group = VGroup(sym_psi, sym_hbar, sym_dt)
        # 5. Animation Sequence
        # Intro: Fade in axes and labels (1.5s)
        # Narration: "Mr. Schrödinger wrote a special rule to explain this."
        self.play(
            Create(axes), 
            Write(labels), 
            run_time=1.5,
            rate_func=smooth
        )
        # Appear: Wave and Symbols (1.5s)
        self.play(
            Create(envelope),
            Create(wave),
            FadeIn(symbols_group),
            run_time=1.5,
            rate_func=smooth
        )
        # Main Action: Wiggle, Dance, Spread (6.5s)
        # Narration: "His rule describes how that magic ripple wiggles, dances, and spreads out across the water..."
        # We animate the trackers to simulate physics
        self.play(
            mu.animate.set_value(2),        # Move right ("Dances")
            sigma.animate.set_value(1.2),   # Widen ("Spreads out")
            t.animate.set_value(3),         # Oscillate ("Wiggles")
            # Move symbols along with the wave to simulate floating
            sym_psi.animate.move_to(axes.c2p(2, 1.8)).rotate(0.2),
            sym_hbar.animate.move_to(axes.c2p(0.5, -1.8)).rotate(-0.2),
            sym_dt.animate.move_to(axes.c2p(3.5, -1.5)).rotate(0.1),
            run_time=6.5,
            rate_func=linear # Linear ensures the wave oscillation (sine) speed is constant
        )
        # Conclusion: Show probability density area (2.232s)
        # Narration: "...showing us where the tiny thing might be."
        # Define area under the envelope to represent probability
        # We recreate the plot logic inside to ensure get_area receives a fresh graph object
        area = always_redraw(lambda: axes.get_area(
            axes.plot(lambda x: 1.5 * np.exp(-((x - mu.get_value())**2) / (2 * sigma.get_value()**2)), color=TEAL),
            x_range=[mu.get_value() - 3*sigma.get_value(), mu.get_value() + 3*sigma.get_value()],
            color=BLUE,
            opacity=0.3
        ))
        self.play(
            FadeIn(area),
            # Gentle final drift for symbols
            sym_psi.animate.shift(UP*0.2),
            sym_hbar.animate.shift(DOWN*0.2),
            run_time=2.232,
            rate_func=smooth
        )
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 11.732
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
