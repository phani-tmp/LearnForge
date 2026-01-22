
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
        # 1. SETUP OBJECTS
        # ---------------------------------------------------------
        # Formula overlay: q . k = sum(q_i * k_i)
        # Using Text() as Text/LaTeX is strictly forbidden
        formula_text = Text("q . k = sum(q_i * k_i)", font_size=40, color=BLUE)
        formula_text.to_edge(UP, buff=1.0)
        # Value Tracker for dimensions (d_k)
        # Starts at 1 (standard normal), goes up to represent high dimensions
        dk_tracker = ValueTracker(1)
        # Axes for the distribution
        # X: Value of dot product, Y: Probability Density
        axes = Axes(
            x_range=[-20, 20, 5],
            y_range=[0, 0.5, 0.1],
            x_length=10,
            y_length=4,
            axis_config={"include_tip": True, "color": GREY},
            tips=False
        )
        axes.to_edge(DOWN, buff=1.0)
        # Labels for Axes
        x_label = Text("Value", font_size=20, color=GREY).next_to(axes.x_axis, RIGHT)
        y_label = Text("Probability", font_size=20, color=GREY).next_to(axes.y_axis, UP)
        # Dynamic Curve: Normal Distribution
        # Mean = 0, Variance = d_k (so Standard Deviation = sqrt(d_k))
        # As d_k increases, sigma increases, curve flattens and widens
        def get_distribution_curve():
            d_k = dk_tracker.get_value()
            sigma = np.sqrt(d_k)
            mu = 0
            # Gaussian function
            fn = lambda x: (1 / (sigma * np.sqrt(2 * np.pi))) * np.exp(-0.5 * ((x - mu) / sigma) ** 2)
            return axes.plot(fn, color=YELLOW, stroke_width=4)
        curve = always_redraw(get_distribution_curve)
        # Dynamic Labels
        # d_k label (Dimensions)
        def get_dk_label():
            val = int(dk_tracker.get_value())
            return Text(f"Dimensions (d_k): {val}", font_size=24, color=WHITE).next_to(axes, UP, buff=0.5).to_edge(LEFT, buff=2)
        dk_label = always_redraw(get_dk_label)
        # Variance label
        # Grows in size and value to represent "Wild Variance"
        def get_var_label():
            val = int(dk_tracker.get_value())
            # Scale font size slightly with value to emphasize growth
            size = 24 + (val * 0.5) 
            return Text(f"Variance: {val}", font_size=size, color=RED).next_to(axes, UP, buff=0.5).to_edge(RIGHT, buff=2)
        var_label = always_redraw(get_var_label)
        # 2. ANIMATION SEQUENCE
        # ---------------------------------------------------------
        # Segment 1: Intro Formula (0s - 3s)
        # "To explain why this growth occurs..."
        self.play(Write(formula_text), run_time=2)
        self.wait(1)
        # Segment 2: Initial Distribution (3s - 6s)
        # "...if the components of Q and K are independent random variables..."
        initial_group = VGroup(axes, x_label, y_label, curve, dk_label, var_label)
        self.play(FadeIn(initial_group), run_time=2)
        self.wait(1)
        # Segment 3: Widening / Increasing Dimensions (6s - 11s)
        # "...their dot product will have a variance equal to d-k."
        # We animate d_k from 1 to 30. The curve will flatten significantly.
        self.play(
            dk_tracker.animate.set_value(30),
            run_time=5,
            rate_func=linear
        )
        # Segment 4: Conclusion (11s - 13.9s)
        # "High dimensions mean wild variance."
        # Highlight the Variance label to show it has grown large
        # Create a static copy for the final effect to avoid always_redraw issues during transform
        final_var_text = Text("WILD VARIANCE", font_size=48, color=RED).move_to(var_label.get_center())
        self.play(
            ReplacementTransform(var_label, final_var_text),
            formula_text.animate.set_color(GREY), # Dim the formula to focus on variance
            run_time=1.5
        )
        # Subtle pulse to end
        self.play(
            ScaleInPlace(final_var_text, 1.2),
            run_time=1.4
        )
        # Total estimated time: ~13.9s
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 13.916
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
