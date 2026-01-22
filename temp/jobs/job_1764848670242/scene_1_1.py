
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

class MyScene(MovingCameraScene):
    def construct(self):
        # NO HEADER - Handled by UI
        
        # Main Content
        # Setup the coordinate plane
        plane = NumberPlane(
            background_line_style={
                "stroke_color": TEAL,
                "stroke_width": 1,
                "stroke_opacity": 0.3
            },
            axis_config={"stroke_color": WHITE}
        )
        # Define two distinct points
        # Point 1: (-2, -1)
        # Point 2: (3, 2)
        p1_loc = LEFT * 2 + DOWN * 1
        p2_loc = RIGHT * 3 + UP * 2
        dot1 = Dot(point=p1_loc, color=YELLOW, radius=0.12)
        dot2 = Dot(point=p2_loc, color=YELLOW, radius=0.12)
        dots = VGroup(dot1, dot2)
        # Create labels (Text only, no LaTeX)
        label1 = Text("P1", font="Arial", font_size=20).next_to(dot1, UL, buff=0.1)
        label2 = Text("P2", font="Arial", font_size=20).next_to(dot2, DR, buff=0.1)
        labels = VGroup(label1, label2)
        # Define the line segments
        # Initial segment connecting the two points
        segment = Line(p1_loc, p2_loc, color=BLUE)
        # The "Infinite" line
        # Calculate direction vector to extend line off-screen
        # Vector = (3 - (-2), 2 - (-1)) = (5, 3)
        # We extend sufficiently far in both directions
        start_inf = p1_loc - np.array([5, 3, 0]) * 4
        end_inf = p2_loc + np.array([5, 3, 0]) * 4
        infinite_line = Line(start_inf, end_inf, color=BLUE, stroke_width=4)
        # ---------------------------------------------------------
        # ANIMATION SEQUENCE (Total time: ~13.052s)
        # ---------------------------------------------------------
        # 1. Setup Grid (0s - 3.5s)
        # "Imagine you have a blank coordinate plane..."
        self.play(
            Create(plane, run_time=3, lag_ratio=0.1)
        )
        self.wait(0.5)
        # 2. Points Appear (3.5s - 6.5s)
        # "...and you mark exactly two distinct points on it."
        self.play(
            FadeIn(dots, scale=0.5),
            Write(labels),
            run_time=2
        )
        self.play(
            dot1.animate.scale(1.2),
            dot2.animate.scale(1.2),
            run_time=0.5
        )
        self.play(
            dot1.animate.scale(1/1.2),
            dot2.animate.scale(1/1.2),
            run_time=0.5
        )
        # 3. Connect Points (6.5s - 9.0s)
        # "In geometry, these two points are all you need..."
        self.play(
            Create(segment),
            run_time=2.5
        )
        # 4. Extend Line (9.0s - 13.052s)
        # "...to define a single, unique straight line that passes through both of them forever."
        self.play(
            ReplacementTransform(segment, infinite_line),
            run_time=3
        )
        # Final pause to fill exact time and let visual sink in
        self.wait(1.052)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 13.052
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
