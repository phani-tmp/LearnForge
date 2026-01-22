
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
        # Scene 1: The Magic Wavy Water - Part 2
        # Inner logic for Manim scene
        # 1. Setup Objects
        # Colors
        MAP_COLOR = "#E3DAC9"  # Parchment/Map color
        INK_COLOR = "#3E2723"  # Dark brown for map details
        WAVE_COLOR = BLUE
        PSI_COLOR = YELLOW
        # Value Tracker for wave animation (time)
        t_tracker = ValueTracker(0)
        # A. The Treasure Map (Scroll)
        # We create a scroll that will "unroll"
        scroll_body = Rectangle(height=4.5, width=0.1, fill_color=MAP_COLOR, fill_opacity=1, color=INK_COLOR)
        left_handle = RoundedRectangle(corner_radius=0.1, height=5, width=0.3, fill_color=INK_COLOR, fill_opacity=1, color=BLACK)
        right_handle = RoundedRectangle(corner_radius=0.1, height=5, width=0.3, fill_color=INK_COLOR, fill_opacity=1, color=BLACK)
        # Initial position (rolled up)
        scroll_group = VGroup(left_handle, scroll_body, right_handle).arrange(RIGHT, buff=0)
        # B. The Grid/Map Markings (To appear on the scroll)
        grid = NumberPlane(
            x_range=[-4, 4, 1],
            y_range=[-2, 2, 1],
            background_line_style={"stroke_color": INK_COLOR, "stroke_width": 1, "stroke_opacity": 0.2},
            axis_config={"stroke_opacity": 0} # Hide axes, just show grid
        )
        # Mask the grid so it only shows within the scroll (simulated by length)
        grid.width = 0 # Start hidden
        # C. The Magic Wave (Schrodinger's Wave Function)
        # Using always_redraw to animate the wave based on t_tracker
        def get_wave():
            t = t_tracker.get_value()
            # A wave packet: Envelope e^(-x^2) * oscillating part sin(kx - wt)
            # This creates a "wiggling" localized wave
            func = lambda x: 1.0 * np.exp(-0.3 * x**2) * np.sin(3 * x - 2 * t)
            graph = FunctionGraph(
                func,
                x_range=[-3.5, 3.5],
                color=WAVE_COLOR,
                stroke_width=4
            )
            return graph
        wave = always_redraw(get_wave)
        # D. The Psi Symbol (Ψ)
        # It floats above the center where the wave is strongest
        psi_symbol = Text(r"\Psi", color=PSI_COLOR).scale(2.5)
        psi_glow = Text(r"\Psi", color=PSI_COLOR).scale(2.5).set_opacity(0.4) # Simple glow effect
        def update_psi(mob):
            # Bobbing motion: Moves slightly up and down with a sine wave independent of the main wave
            t = t_tracker.get_value()
            bobbing = 0.2 * np.sin(2 * t)
            mob.move_to(UP * (1.8 + bobbing))
        psi_group = VGroup(psi_glow, psi_symbol)
        psi_group.add_updater(update_psi)
        # Text Labels
        label_rule = Text("Schrödinger's Rule", font_size=36, color=INK_COLOR).next_to(scroll_body, UP, buff=3.5) # Initially far up
        label_splash = Text("Likely Splash Zone", font_size=28, color=BLUE).next_to(scroll_body, DOWN, buff=0.5)
        # 2. Animation Sequence (Total ~12.5s)
        # Step 1: Unroll the Map (0s - 2.5s)
        self.play(FadeIn(scroll_group))
        self.play(
            scroll_body.animate.stretch_to_fit_width(8),
            left_handle.animate.shift(LEFT * 4),
            right_handle.animate.shift(RIGHT * 4),
            run_time=2,
            rate_func=smooth
        )
        # Fix grid size to match open scroll and fade in
        grid.width = 8
        self.play(FadeIn(grid), run_time=1)
        # Step 2: The Wave Appears (2.5s - 5.5s)
        # Start the time tracker
        self.add(wave) # Add logic
        self.play(
            Create(wave),
            t_tracker.animate.set_value(2), # Advance time slightly during creation
            run_time=2
        )
        # Step 3: Psi Appears (5.5s - 8s)
        self.play(
            Write(psi_group),
            label_rule.animate.next_to(scroll_body, UP, buff=0.2), # Move label down
            run_time=2
        )
        # Step 4: Wave Dynamics & Explanation (8s - 12.45s)
        # Show the "Likely Splash Zone" text
        self.play(FadeIn(label_splash), run_time=1)
        # Continue wave motion for the remainder
        self.play(
            t_tracker.animate.set_value(10), # Continue time flow
            run_time=3.45,
            rate_func=linear
        )
        # Cleanup (Optional, but good practice)
        psi_group.remove_updater(update_psi)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 12.452
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
