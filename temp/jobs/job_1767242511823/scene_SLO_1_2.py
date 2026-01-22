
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
                # Setup Title and Subtitle
                title = MathTex(r"\text{Method of Exhaustion}").to_edge(UP)
                subtitle = MathTex(r"\text{Approximating Area with Polygons}").next_to(title, DOWN, buff=0.2).scale(0.8)
                # Setup Main Circle
                # Using a radius that fits well within the screen
                radius_val = 2.5
                circle = Circle(radius=radius_val, color=WHITE, stroke_width=4)
                # Initial State: Triangle (n=3)
                # RegularPolygon creates a polygon inscribed in a circle of given radius
                current_n = 3
                poly = RegularPolygon(n=current_n, radius=radius_val, color=BLUE)
                poly.set_fill(BLUE, opacity=0.4)
                # Label for number of sides
                n_label = MathTex(fr"n = {current_n}").next_to(circle, DOWN, buff=0.5)
                # Animation Sequence
                # 1. Intro Text and Circle (approx 3s)
                self.play(Write(title), FadeIn(subtitle), run_time=1.5)
                self.play(Create(circle), run_time=1.5)
                # 2. Show first polygon (Triangle) (approx 1.5s)
                self.play(
                    DrawBorderThenFill(poly), 
                    Write(n_label), 
                    run_time=1.5
                )
                # 3. Transform Loop: Square -> Pentagon -> Hexagon
                # Logic: Create the next polygon and transform the current one into it
                # This visualizes the "exhaustion" of the empty space
                target_sides = [4, 5, 6]
                for n in target_sides:
                    # Create target polygon
                    next_poly = RegularPolygon(n=n, radius=radius_val, color=BLUE)
                    next_poly.set_fill(BLUE, opacity=0.4)
                    # Create target label
                    next_label = MathTex(fr"n = {n}").next_to(circle, DOWN, buff=0.5)
                    # Perform smooth transformation
                    self.play(
                        Transform(poly, next_poly),
                        Transform(n_label, next_label),
                        run_time=1.5,
                        rate_func=smooth
                    )
                    self.wait(0.5)
                # 4. Highlight the shrinking gap (approx 2s)
                # For a hexagon (n=6), vertices are at 0, 60, 120... 
                # The gap is largest at the midpoints of the arcs (e.g., 30, 90 degrees).
                # We point an arrow to the gap at the top-right (approx 30 degrees).
                gap_point = circle.point_at_angle(30 * DEGREES)
                arrow_start = gap_point + UR * 1.5
                gap_arrow = Arrow(start=arrow_start, end=gap_point, color=YELLOW, buff=0.1)
                gap_text = MathTex(r"\text{Gap shrinks}").next_to(gap_arrow.get_start(), UP)
                self.play(Create(gap_arrow), Write(gap_text), run_time=1.0)
                # Final wait to reach ~13s total duration
                self.wait(1.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 13.076
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
