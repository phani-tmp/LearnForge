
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
        # 1. Setup the axes (L-shaped graph)
        # Using standard Axes to represent the ROC graph structure
        axes = Axes(
            x_range=[0, 1.2, 0.2],
            y_range=[0, 1.2, 0.2],
            x_length=6,
            y_length=6,
            axis_config={
                "color": GREY, 
                "include_tip": True,
                "tip_width": 0.2,
                "tip_height": 0.2
            }
        )
        axes.center()
        # 2. Create the highlight for the Y-axis (Green)
        # We copy the y-axis from the axes object to overlay a green version
        y_axis_highlight = axes.get_y_axis().copy()
        y_axis_highlight.set_color(GREEN)
        y_axis_highlight.set_stroke(width=6)
        # 3. Create the labels
        # Using Text objects as requested (No Text/LaTeX)
        label_tpr = Text("True Positive Rate", font_size=24, color=GREEN)
        label_sens = Text("(Sensitivity)", font_size=20, color=GREEN)
        # Group labels and arrange them vertically relative to each other
        y_label_group = VGroup(label_tpr, label_sens)
        y_label_group.arrange(DOWN, buff=0.1)
        # Rotate the label group 90 degrees to align with the vertical axis
        y_label_group.rotate(90 * DEGREES)
        # Position the label group to the left of the highlighted axis
        y_label_group.next_to(y_axis_highlight, LEFT, buff=0.3)
        # 4. Create the checkmark icon
        # Constructing a checkmark using two lines
        check_p1 = ORIGIN
        check_p2 = 0.2 * DR + 0.1 * DOWN
        check_p3 = 0.6 * RIGHT + 0.6 * UP
        line1 = Line(check_p1, check_p2, color=GREEN, stroke_width=8)
        line2 = Line(check_p2, check_p3, color=GREEN, stroke_width=8)
        checkmark = VGroup(line1, line2)
        checkmark.move_to(ORIGIN) # Reset center
        # Position checkmark visually above the Y-axis label
        checkmark.next_to(y_label_group, UP, buff=0.5)
        # --- Animations Sequence (Total ~14.132s) ---
        # Time: 0s - 2s
        # Narration: "We do this using the ROC curve..."
        self.play(Create(axes), run_time=2.0)
        # Time: 2s - 3s
        # Narration: "...which plots two competing metrics."
        self.wait(1.0)
        # Time: 3s - 4.5s
        # Narration: "The vertical axis represents the True Positive Rate..."
        self.play(Create(y_axis_highlight), run_time=1.5)
        # Time: 4.5s - 7s
        # Labeling the axis
        self.play(Write(y_label_group), run_time=2.5)
        # Time: 7s - 8s
        # Narration: "...or sensitivity..."
        self.wait(1.0)
        # Time: 8s - 10s
        # Narration: "...meaning how many actual complication cases we correctly identify."
        # Animate checkmark creation and a small pulse to emphasize "correct identification"
        self.play(Create(checkmark), run_time=1.0)
        self.play(
            checkmark.animate.scale(1.2),
            run_time=0.5
        )
        self.play(
            checkmark.animate.scale(1/1.2),
            run_time=0.5
        )
        # Time: 10s - 14.132s
        # Hold final state
        self.wait(4.132)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 14.132
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
