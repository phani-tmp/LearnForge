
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
        # Setup: Define the large value representing the unscaled dot product
        # Using a large number text colored RED to indicate high variance/danger
        large_value = Text("100", font_size=96, color=RED).shift(UP * 2)
        large_label = Text("Large Dot Product", font_size=24, color=RED).next_to(large_value, UP)
        # Setup: Define the division operation elements
        # A division line and the scaling factor sqrt(d_k)
        division_line = Line(LEFT, RIGHT, color=WHITE).scale(0.8).next_to(large_value, DOWN, buff=0.1)
        divisor_text = Text("sqrt(d_k)", font_size=40, color=YELLOW).next_to(division_line, DOWN, buff=0.15)
        division_group = VGroup(division_line, divisor_text)
        # Setup: Define the result after scaling
        # A small number text colored GREEN to indicate normalized/safe
        small_value = Text("1", font_size=96, color=GREEN).move_to(large_value.get_center())
        small_label = Text("Normalized", font_size=24, color=GREEN).next_to(small_value, UP)
        # Setup: Define the Variance Visualization (Bell Curves)
        # Axis line at the bottom
        axis = Line(LEFT * 4, RIGHT * 4, color=GREY).shift(DOWN * 2)
        axis_label = Text("Variance", font_size=20, color=GREY).next_to(axis, RIGHT)
        # Wide Bell Curve (High Variance) - Red
        # Using FunctionGraph with a wide Gaussian formula
        wide_curve = FunctionGraph(
            lambda x: 1.2 * np.exp(-x**2 / 5.0), 
            x_range=[-4, 4], 
            color=RED
        )
        # Align the bottom of the curve to the axis
        wide_curve.move_to(axis.get_center(), aligned_edge=DOWN)
        # Narrow Bell Curve (Unit Variance) - Green
        # Using FunctionGraph with a standard Gaussian formula
        narrow_curve = FunctionGraph(
            lambda x: 3.0 * np.exp(-x**2 / 0.5), 
            x_range=[-4, 4], 
            color=GREEN
        )
        narrow_curve.move_to(axis.get_center(), aligned_edge=DOWN)
        # --- Animations ---
        # 1. Start with the large red dot product value
        # Narration: "To counteract this..."
        self.play(
            FadeIn(large_value, shift=DOWN),
            Write(large_label),
            run_time=2.0
        )
        # 2. Introduce the scaling factor
        # Narration: "...the Transformer introduces a scaling factor. We divide..."
        self.play(
            Create(division_line),
            FadeIn(divisor_text, shift=UP * 0.2),
            run_time=2.0
        )
        # 3. Show the wide variance curve (Context)
        # Narration: "...by the square root of d-k."
        self.play(
            Create(axis),
            Create(wide_curve),
            Write(axis_label),
            run_time=2.0
        )
        # 4. Normalize: Shrink value and snap curve
        # Narration: "This normalizes the variance back to 1..."
        # Group the math components for transformation
        math_cluster = VGroup(large_value, division_line, divisor_text)
        self.play(
            # Transform the math equation into the result '1'
            ReplacementTransform(math_cluster, small_value),
            ReplacementTransform(large_label, small_label),
            # Snap the wide red curve into the narrow green curve
            ReplacementTransform(wide_curve, narrow_curve),
            run_time=1.5
        )
        # 5. Hold for final narration
        # Narration: "...keeping the values manageable."
        self.wait(5.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 13.028
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
