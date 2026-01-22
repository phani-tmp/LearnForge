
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
                # Scene 2: The Magic Map for the Guessing Game - Part 3
        # Visual Plan:
        # 1. Display a room floor with a grid.
        # 2. Show an "X" mark, then remove it (representing the old deterministic way).
        # 3. Fade in bright, pulsating "clouds" of dots in corners (representing probability density).
        # 4. Highlight dark areas to show low probability.
        # 5. Use Text for narration and MathTex for probability notation.
        # Setup the room floor (Square) and a grid overlay
        floor = Square(side_length=6, color=BLUE_E, fill_opacity=0.2, fill_color=BLUE_E)
        grid = NumberPlane(
            x_range=[-3, 3, 1], 
            y_range=[-3, 3, 1], 
            background_line_style={"stroke_color": TEAL, "stroke_width": 2, "stroke_opacity": 0.3}
        )
        room = VGroup(floor, grid)
        # Narration 1
        narr_1 = Text("This map doesn't put an X on the spot.", font_size=32).to_edge(UP)
        # The "X" mark (Manual construction using Lines to ensure shape availability)
        line1 = Line(start=UP + LEFT, end=DOWN + RIGHT)
        line2 = Line(start=UP + RIGHT, end=DOWN + LEFT)
        x_mark = VGroup(line1, line2).set_color(RED).scale(0.5).move_to(ORIGIN)
        # Animation Phase 1: Setup Room and show X
        self.play(
            FadeIn(room),
            Write(narr_1),
            run_time=1.5,
            rate_func=linear
        )
        self.play(
            Create(x_mark),
            run_time=1.0,
            rate_func=smooth
        )
        self.wait(0.5)
        # Narration 2
        narr_2 = Text("Instead, it makes big bright clouds...", font_size=32).to_edge(UP)
        # Create Probability Clouds (High probability areas)
        # Using random dots to simulate a quantum/probability cloud
        # Cluster 1: Top-Left (UL)
        dots_ul = VGroup()
        for _ in range(35):
            # Random position around (-2, 2)
            pos = np.array([-2, 2, 0]) + np.array([np.random.normal(0, 0.4), np.random.normal(0, 0.4), 0])
            dots_ul.add(Dot(radius=0.06, color=YELLOW, fill_opacity=0.6).move_to(pos))
        # Cluster 2: Bottom-Right (DR)
        dots_dr = VGroup()
        for _ in range(35):
            # Random position around (2, -2)
            pos = np.array([2, -2, 0]) + np.array([np.random.normal(0, 0.4), np.random.normal(0, 0.4), 0])
            dots_dr.add(Dot(radius=0.06, color=YELLOW, fill_opacity=0.6).move_to(pos))
        # Add glowing centers for visual emphasis
        glow_ul = Dot(radius=1.2, color=YELLOW, fill_opacity=0.2).move_to([-2, 2, 0])
        glow_dr = Dot(radius=1.2, color=YELLOW, fill_opacity=0.2).move_to([2, -2, 0])
        clouds = VGroup(dots_ul, dots_dr, glow_ul, glow_dr)
        # Animation Phase 2: Remove X, Show Clouds
        self.play(
            FadeOut(x_mark),
            ReplacementTransform(narr_1, narr_2),
            FadeIn(clouds),
            run_time=2.0,
            rate_func=smooth
        )
        # Narration 3
        narr_3 = Text("...where the marble probably is,", font_size=32).to_edge(UP)
        # MathTex for Probability Density (Required)
        prob_eq = MathTex(r"P(\text{loc}) \approx \text{High}").scale(0.8).next_to(glow_ul, RIGHT, buff=0.1)
        # Animation Phase 3: Pulsate Clouds (Probability Density)
        self.play(
            ReplacementTransform(narr_2, narr_3),
            # Pulsating effect: Scale up and increase opacity slightly
            clouds.animate.scale(1.15).set_opacity(0.9),
            Write(prob_eq),
            run_time=2.0,
            rate_func=smooth
        )
        # Narration 4
        narr_4 = Text("and dark empty spots where it probably isn't.", font_size=32).to_edge(UP)
        # Highlight dark area (Low probability)
        dark_arrow = Arrow(start=ORIGIN, end=DL*1.5, color=GREY)
        dark_label = Text("Dark = Low Probability", font_size=20, color=GREY).next_to(dark_arrow, DOWN)
        self.play(
            ReplacementTransform(narr_3, narr_4),
            # Return clouds to normal size (breathing effect)
            clouds.animate.scale(1/1.15).set_opacity(0.6),
            Create(dark_arrow),
            Write(dark_label),
            run_time=2.0,
            rate_func=smooth
        )
        self.wait(1.0)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 9.908
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
