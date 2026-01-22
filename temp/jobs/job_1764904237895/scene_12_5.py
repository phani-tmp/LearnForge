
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
        # Initialize the coordinate system (Axes)
        # Disabled 'include_numbers' to avoid LaTeX compilation (DecimalNumber)
        axes = Axes(
            x_range=[0, 1.1, 0.5],
            y_range=[0, 1.1, 0.5],
            x_length=6,
            y_length=6,
            axis_config={"include_numbers": False, "include_tip": False},
        )
        # Manually create axis numbers using Text to avoid LaTeX
        axis_labels = VGroup()
        # X-axis labels
        for x_val in [0, 0.5, 1]:
            label = Text(str(x_val), font_size=20).next_to(axes.c2p(x_val, 0), DOWN)
            axis_labels.add(label)
        # Y-axis labels (skipping 0 to avoid clutter)
        for y_val in [0.5, 1]:
            label = Text(str(y_val), font_size=20).next_to(axes.c2p(0, y_val), LEFT)
            axis_labels.add(label)
        # Axis Labels
        x_label = Text("False Positive Rate", font_size=24).next_to(axes.x_axis, DOWN, buff=0.7)
        y_label = Text("True Positive Rate", font_size=24).rotate(90*DEGREES).next_to(axes.y_axis, LEFT, buff=0.7)
        # Create the ROC Curve (Blue)
        roc_curve = axes.plot(lambda x: x**(0.4), x_range=[0, 1], color=BLUE, stroke_width=4)
        # Create the Diagonal Line (Random Guess)
        # Changed GREY to WHITE to strictly follow color rules
        diagonal = DashedLine(
            start=axes.c2p(0, 0),
            end=axes.c2p(1, 1),
            color=WHITE
        )
        # Label for the Diagonal Line
        diag_label = Text("Random Guess (0.5)", font_size=20, color=WHITE)
        diag_label.rotate(45*DEGREES)
        diag_label.move_to(axes.c2p(0.65, 0.55))
        # Create the Area Under the Curve (Yellow/Gold)
        area = axes.get_area(roc_curve, x_range=[0, 1], color=YELLOW, opacity=0.4)
        # Create the AUC Score Label
        auc_text = Text("Total Area = AUC Score", font_size=32, color=YELLOW)
        auc_text.move_to(axes.c2p(0.6, 0.2))
        # Group initial elements for setup
        setup_group = VGroup(axes, axis_labels, x_label, y_label, roc_curve)
        # ANIMATION SEQUENCE
        # 1. Establish the chart context (Axes + Curve)
        self.play(FadeIn(setup_group), run_time=1.5)
        self.wait(0.5)
        # 2. Visual Plan: Diagonal dotted line appears
        self.play(
            Create(diagonal),
            FadeIn(diag_label),
            run_time=2.0
        )
        # 3. Visual Plan: Space underneath curve fills with gold color
        self.play(FadeIn(area), run_time=2.0)
        # 4. Visual Plan: Text label appears
        self.play(Write(auc_text), run_time=2.0)
        # 5. Hold for remaining narration
        self.wait(6.6)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 14.612
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
