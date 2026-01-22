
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
                # Setup the main shapes
        radius_val = 2.5
        circle = Circle(radius=radius_val, color=BLUE, stroke_width=4)
        # Start with a hexagon (6 sides) to establish the starting point
        polygon = RegularPolygon(n=6, radius=radius_val, color=YELLOW, stroke_width=4)
        # Text labels
        n_label = MathTex(r"n = 6").to_corner(UL)
        title = MathTex(r"\text{Method of Exhaustion}").to_edge(UP)
        # Group for initial display
        shapes = VGroup(circle, polygon)
        # ANIMATION START (0s)
        # 1. Introduce the shapes
        self.play(
            Create(circle),
            Create(polygon),
            Write(n_label),
            FadeIn(title),
            run_time=1.5,
            rate_func=smooth
        )
        # 2. Rapid Multiplication Sequence (The "Exhaustion")
        # We transform the polygon through increasing side counts
        side_counts = [12, 24, 48, 96]
        for count in side_counts:
            # Create the target polygon
            new_poly = RegularPolygon(n=count, radius=radius_val, color=YELLOW, stroke_width=4)
            # Update the label
            new_label = MathTex(rf"n = {count}").to_corner(UL)
            # Perform the transformation
            self.play(
                Transform(polygon, new_poly),
                ReplacementTransform(n_label, new_label),
                run_time=0.7,
                rate_func=linear
            )
            # Update reference for next loop
            n_label = new_label
        # At this point (approx 4.5s), the polygon looks like the circle
        # 3. Highlight the similarity
        self.play(
            polygon.animate.set_color(GOLD), 
            FadeOut(title),
            run_time=0.5
        )
        # 4. The Zoom (Microscopic Difference)
        # To simulate a camera zoom without changing camera settings, 
        # we scale the objects up significantly around a specific point (the top edge).
        zoom_point = circle.get_top()
        zoom_factor = 20
        # Group everything to scale together
        zoom_group = VGroup(circle, polygon)
        self.play(
            # Scale up and shift down to keep the top edge in view
            zoom_group.animate.scale(zoom_factor, about_point=zoom_point).shift(DOWN * 3),
            FadeOut(n_label),
            # Thin the lines so the gap is distinct when zoomed
            circle.animate.set_stroke(width=15), # Scaled width visual compensation
            polygon.animate.set_stroke(width=15),
            run_time=3.0,
            rate_func=smooth
        )
        # Adjust stroke width to be sharp after zoom for clarity
        self.play(
            circle.animate.set_stroke(width=3),
            polygon.animate.set_stroke(width=3),
            run_time=0.5
        )
        # 5. The Limit Equation
        # Show that the gap vanishes as n approaches infinity
        limit_text = MathTex(
            r"\lim_{n \to \infty} \text{Area}_{\text{poly}} = \text{Area}_{\text{circle}}"
        )
        limit_text.scale(1.5) # Scale text to match the zoomed aesthetic
        limit_text.set_color_by_tex("poly", GOLD)
        limit_text.set_color_by_tex("circle", BLUE)
        limit_text.move_to(DOWN * 2) # Position in the empty space below the magnified edge
        # Indicate the gap
        gap_arrow = Arrow(start=UP*2, end=UP*3.5, color=RED)
        gap_label = MathTex(r"\text{Error} \to 0", color=RED).next_to(gap_arrow, RIGHT)
        self.play(Write(limit_text), run_time=2.0)
        self.play(FadeIn(gap_arrow), Write(gap_label), run_time=1.0)
        self.wait(1.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 12.116
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
