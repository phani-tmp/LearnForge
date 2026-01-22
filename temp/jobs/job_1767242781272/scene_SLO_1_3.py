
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
                # Scene 1: Ancient Beginnings: The Method of Exhaustion and Archimedes - Part 3
        # 1. Setup variables
        radius = 3.0
        center_point = ORIGIN
        # 2. Create the main Circle
        # Represents the target area
        main_circle = Circle(radius=radius, color=WHITE, stroke_width=4)
        # 3. Define helper to create inscribed polygons
        # We rotate polygons so an edge midpoint is always at the very top (UP)
        # This allows us to visualize the gap clearly at the same spot.
        def create_polygon(n, color=BLUE):
            poly = RegularPolygon(n=n, radius=radius, color=color)
            poly.set_fill(color, opacity=0.3)
            # Rotate so an edge is at the top. 
            # Vertex 0 is at 0 rads. Edge midpoint is at pi/n. We want it at pi/2.
            # Rotation = pi/2 - pi/n
            rotation_angle = PI/2 - PI/n
            poly.rotate(rotation_angle)
            return poly
        def create_gap_indicator(n):
            # Calculates the distance from the circle top to the polygon edge midpoint
            # Apothem = r * cos(pi/n)
            apothem = radius * np.cos(PI/n)
            # Line from Circle Top to Polygon Edge
            line = Line(
                start=main_circle.get_top(), 
                end=UP * apothem, 
                color=RED, 
                stroke_width=6
            )
            return line
        # 4. Initialize objects for n=4 (Square)
        n_start = 4
        poly_current = create_polygon(n_start)
        gap_line_current = create_gap_indicator(n_start)
        label_n = MathTex(r"n = 4").to_corner(UL).shift(RIGHT)
        # Label for the gap
        gap_label = MathTex(r"\text{Error}", color=RED).next_to(gap_line_current, RIGHT, buff=0.2).scale(0.8)
        # 5. Animation Sequence
        # Intro: Show Circle and Square
        self.play(
            Create(main_circle),
            FadeIn(poly_current),
            Write(label_n),
            run_time=1.5,
            rate_func=smooth
        )
        # Highlight the initial gap
        self.play(
            Create(gap_line_current),
            FadeIn(gap_label),
            run_time=1.0,
            rate_func=smooth
        )
        # Sequence of side counts: Square -> Hexagon -> Octagon -> 16-gon
        steps = [6, 8, 16]
        for n_next in steps:
            # Create new objects
            poly_next = create_polygon(n_next)
            gap_line_next = create_gap_indicator(n_next)
            label_next = MathTex(fr"n = {n_next}").move_to(label_n)
            # Adjust gap label position slightly for the shrinking line
            gap_label_target = gap_label.copy().next_to(gap_line_next, RIGHT, buff=0.2)
            if n_next == 16:
                # Move label closer/scale down as it gets tiny
                gap_label_target.scale(0.8).shift(LEFT * 0.1)
            # Transform
            self.play(
                ReplacementTransform(poly_current, poly_next),
                ReplacementTransform(gap_line_current, gap_line_next),
                ReplacementTransform(label_n, label_next),
                Transform(gap_label, gap_label_target),
                run_time=2.5, # Slow enough to see the change
                rate_func=smooth
            )
            # Update references
            poly_current = poly_next
            gap_line_current = gap_line_next
            label_n = label_next
        # 6. Final Emphasis on "Exhaustion"
        # Flash the tiny gap and show the Limit equation
        limit_text = MathTex(r"\text{Error} \to 0").next_to(gap_label, DOWN)
        limit_text.set_color(RED)
        self.play(
            FocusOn(gap_line_current),
            run_time=1.0
        )
        self.play(
            Write(limit_text),
            poly_current.animate.set_opacity(0.6), # Darken polygon to show fit
            run_time=1.4,
            rate_func=smooth
        )
        self.wait(1.0)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 12.404
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
