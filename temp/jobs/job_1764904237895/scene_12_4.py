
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
try:
    from manim_chemistry import *
except ImportError:
    pass

class MyScene(MovingCameraScene):
    def construct(self):
        # NO HEADER - Handled by UI
        
        # Main Content
        # COORDS & SETUP
        # Define graph properties relative to screen center
        graph_origin = 2.5 * DOWN + 3 * LEFT
        axis_length = 5.5
        scale_factor = 5.0  # Length of the unit 1 on the graph
        # AXES CREATION
        # Manual lines to avoid LaTeX dependencies in Axes()
        x_axis = Line(start=graph_origin, end=graph_origin + RIGHT * axis_length, color=WHITE, stroke_width=4)
        y_axis = Line(start=graph_origin, end=graph_origin + UP * axis_length, color=WHITE, stroke_width=4)
        # Axis Labels (Using Text, not Text)
        x_label = Text("False Positive Rate (1 - Specificity)", font_size=24).next_to(x_axis, DOWN, buff=0.3)
        y_label = Text("True Positive Rate (Sensitivity)", font_size=24).rotate(90 * DEGREES).next_to(y_axis, LEFT, buff=0.3)
        # Numerical markers (0 and 1)
        origin_label = Text("0", font_size=20).next_to(graph_origin, DL, buff=0.1)
        x_max_label = Text("1", font_size=20).next_to(graph_origin + RIGHT * scale_factor, DOWN, buff=0.2)
        y_max_label = Text("1", font_size=20).next_to(graph_origin + UP * scale_factor, LEFT, buff=0.2)
        axes_group = VGroup(x_axis, y_axis, x_label, y_label, origin_label, x_max_label, y_max_label)
        # BASELINE (Diagonal)
        # Represents random guessing, helps visualize the "bowing"
        baseline_end = graph_origin + RIGHT * scale_factor + UP * scale_factor
        baseline = DashedLine(start=graph_origin, end=baseline_end, color=GREY, stroke_opacity=0.5)
        # THE ROC CURVE
        # A CubicBezier that starts at (0,0), ends at (1,1), and bows heavily towards (0,1)
        start_pt = graph_origin
        end_pt = baseline_end
        # Control points to create the "bow" shape
        c1 = graph_origin + UP * (scale_factor * 0.8) # Pulls vertically up fast
        c2 = graph_origin + UP * scale_factor + RIGHT * (scale_factor * 0.25) # Keeps it high
        roc_curve = CubicBezier(start_pt, c1, c2, end_pt, color=BLUE, stroke_width=6)
        # TARGET ZONE
        # Top left corner (0, 1)
        target_coords = graph_origin + UP * scale_factor
        target_circle = Circle(radius=0.4, color=GREEN, stroke_width=4).move_to(target_coords)
        target_glow = Circle(radius=0.4, color=GREEN, fill_opacity=0.3, stroke_width=0).move_to(target_coords)
        target_label = Text("Ideal", font_size=20, color=GREEN).next_to(target_circle, UP)
        target_group = VGroup(target_circle, target_glow, target_label)
        # ANIMATION SEQUENCE (Total approx 14s)
        # 1. Setup Scene (2s)
        self.play(
            FadeIn(axes_group),
            Create(baseline),
            run_time=2.0
        )
        # 2. Draw the Curve (5s)
        # "The blue curve itself is created by testing every possible probability threshold."
        self.play(
            Create(roc_curve),
            run_time=5.0,
            rate_func=linear
        )
        # 3. Highlight the Bowing (3s)
        # "As the curve bows toward the top-left corner..."
        # We use an arrow to indicate the direction of the "bow" away from the diagonal
        bow_arrow = Arrow(
            start=baseline.get_center(), 
            end=roc_curve.point_from_proportion(0.5), 
            color=YELLOW, 
            buff=0.1
        )
        self.play(
            GrowArrow(bow_arrow),
            run_time=1.5
        )
        self.play(
            FadeOut(bow_arrow),
            run_time=1.5
        )
        # 4. Target Zone Pulse (4s)
        # "...indicates the model is achieving high sensitivity without triggering too many false alarms."
        self.play(
            FadeIn(target_group),
            run_time=1.0
        )
        # Pulse animation: Scale up and fade out a copy
        pulse_copy = target_circle.copy()
        self.play(
            pulse_copy.animate.scale(2.5).set_opacity(0),
            target_glow.animate.set_opacity(0.6),
            run_time=1.5
        )
        self.play(
            target_glow.animate.set_opacity(0.3),
            run_time=1.5
        )
        self.wait(0.06)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 14.06
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
