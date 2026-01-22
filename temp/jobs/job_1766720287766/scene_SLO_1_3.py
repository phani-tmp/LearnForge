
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
                # Scene 1: How Tiny Things Move Like Water Waves - Part 3
        # Duration: ~7.844 seconds
        # Setup the wave motion tracker
        time_tracker = ValueTracker(0)
        # 1. VISUAL: The Map (Grid)
        # A semi-transparent grid representing the coordinate system/space
        grid = NumberPlane(
            x_range=[-8, 8, 1],
            y_range=[-5, 5, 1],
            background_line_style={
                "stroke_color": TEAL,
                "stroke_width": 2,
                "stroke_opacity": 0.3
            },
            axis_config={"stroke_opacity": 0} # Hide main axes for cleaner look
        )
        # 2. VISUAL: The Glowing Blue Waves
        # We use a sine wave that shifts phase based on the time_tracker
        # Main wave line
        wave = always_redraw(lambda: FunctionGraph(
            lambda x: np.sin(2 * x - time_tracker.get_value()) + 0.5 * np.sin(3 * x - time_tracker.get_value()),
            x_range=[-7.5, 7.5],
            color=BLUE
        ).set_stroke(width=4))
        # Glow effect (wider, semi-transparent copy behind)
        wave_glow = always_redraw(lambda: FunctionGraph(
            lambda x: np.sin(2 * x - time_tracker.get_value()) + 0.5 * np.sin(3 * x - time_tracker.get_value()),
            x_range=[-7.5, 7.5],
            color=BLUE
        ).set_stroke(width=12, opacity=0.3))
        wave_group = VGroup(wave_glow, wave)
        # 3. VISUAL: The Schrödinger Equation
        # "The Schrödinger equation is just a special map."
        schrodinger_eq = MathTex(
            r"i\hbar \frac{\partial}{\partial t}\Psi = \hat{H}\Psi"
        )
        schrodinger_eq.to_edge(UP).set_color(YELLOW).set_z_index(5)
        eq_bg = SurroundingRectangle(schrodinger_eq, color=BLACK, fill_opacity=0.7, buff=0.2)
        eq_group = VGroup(eq_bg, schrodinger_eq)
        # 4. VISUAL: Arrow pointing to the crest
        # We create an arrow that tracks a specific peak of the wave
        arrow = Arrow(start=UP, end=DOWN, color=RED, buff=0)
        arrow_label = MathTex(r"\vec{v}", color=RED).scale(0.8)
        # Updater to make arrow track a specific crest
        # We approximate a crest tracking for visual effect
        def arrow_updater(mob):
            t = time_tracker.get_value()
            # Arbitrary function to follow a "hump" moving right
            # x moves linearly with t
            target_x = -2 + (t * 0.5) 
            # Calculate y at that x based on the wave function used above
            target_y = np.sin(2 * target_x - t) + 0.5 * np.sin(3 * target_x - t)
            # Position arrow above this point
            start_point = np.array([target_x, target_y + 1.5, 0])
            end_point = np.array([target_x, target_y + 0.2, 0])
            mob.put_start_and_end_on(start_point, end_point)
        arrow.add_updater(arrow_updater)
        # Label follows arrow
        arrow_label.add_updater(lambda m: m.next_to(arrow, UP, buff=0.1))
        # --- ANIMATION SEQUENCE ---
        # Start the flow immediately (linear rate for constant flow)
        self.play(
            time_tracker.animate.set_value(2),
            FadeIn(wave_group, run_time=1.5),
            run_time=2,
            rate_func=linear
        )
        # Narration: "The Schrödinger equation is just a special map."
        # Fade in the grid (Map) and the Equation
        self.play(
            Create(grid),
            Write(eq_group),
            time_tracker.animate.set_value(4),
            run_time=2,
            rate_func=linear
        )
        # Narration: "It helps us figure out how those ripples move..."
        # Show the arrow tracking the wave
        self.add(arrow, arrow_label)
        self.play(
            FadeIn(arrow),
            FadeIn(arrow_label),
            time_tracker.animate.set_value(5),
            run_time=1,
            rate_func=linear
        )
        # Narration: "...and where they are flowing next."
        # Continue motion to fill time
        self.play(
            time_tracker.animate.set_value(7.8), # Continue flow to end
            run_time=2.844,
            rate_func=linear
        )
        # Cleanup updaters just in case
        arrow.remove_updater(arrow_updater)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 7.844
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
