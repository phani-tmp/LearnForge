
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
        # Scene: SLO 10: Model Evaluation Metrics - Precision (Part 3)
        # Focus: Visualizing Precision as the ratio of True Positives to all Predicted Positives.
        title = Text("Precision", font_size=48).to_edge(UP)
        # 1. Setup the "Predicted Positive" Cluster
        # These are all patients the model flagged as 'Sepsis'.
        # Red = Actually Sick (True Positive)
        # Blue = Actually Healthy (False Positive - False Alarm)
        tp_dots = VGroup(*[Circle(radius=0.15, color=RED, fill_opacity=1) for _ in range(6)])
        fp_dots = VGroup(*[Circle(radius=0.15, color=BLUE, fill_opacity=1) for _ in range(2)])
        # Group them into a single predicted set
        all_pred_dots = VGroup(*tp_dots, *fp_dots)
        all_pred_dots.arrange_in_grid(rows=2, cols=4, buff=0.4)
        # Create a container representing the Model's "Sepsis" bin
        pred_box = Rectangle(width=4.5, height=2.5, color=YELLOW)
        pred_box.move_to(all_pred_dots.get_center())
        pred_label = Text("Model Prediction: \"Sepsis\"", font_size=24, color=YELLOW).next_to(pred_box, UP)
        # Group for animation
        prediction_cluster = VGroup(pred_box, pred_label, all_pred_dots)
        prediction_cluster.move_to(ORIGIN)
        # 2. Prepare Formula Elements (No LaTeX)
        eq_label = Text("Precision =", font_size=40)
        num_text = Text("True Positives", font_size=28, color=RED)
        den_tp = Text("True Positives", font_size=28, color=RED)
        den_plus = Text("+", font_size=28)
        den_fp = Text("False Positives", font_size=28, color=BLUE)
        # Assemble Denominator
        den_group = VGroup(den_tp, den_plus, den_fp).arrange(RIGHT, buff=0.2)
        # Fraction Line
        div_line = Line(LEFT, RIGHT, color=WHITE).match_width(den_group).scale(1.1)
        # Assemble Fraction
        fraction = VGroup(num_text, div_line, den_group).arrange(DOWN, buff=0.2)
        # Full Formula Layout
        formula_group = VGroup(eq_label, fraction).arrange(RIGHT, buff=0.5)
        # ANIMATION SEQUENCE
        # Intro: Show the bucket of predictions
        self.play(Write(title), FadeIn(prediction_cluster))
        self.wait(1)
        # Action: Highlight True Positives
        # Narration: "When the AI raises an alarm... how often is it right?"
        self.play(
            tp_dots.animate.scale(1.2),
            fp_dots.animate.set_opacity(0.3),
            run_time=1.5
        )
        self.wait(0.5)
        # Transition: Move cluster left to make room for formula
        self.play(
            prediction_cluster.animate.shift(LEFT * 3.5),
            tp_dots.animate.scale(1/1.2), # Reset scale
            fp_dots.animate.set_opacity(1), # Reset opacity
            run_time=1
        )
        # Build the Formula
        # Move formula into place on the right
        formula_group.move_to(RIGHT * 2.5)
        self.play(Write(eq_label))
        # Visual Logic: TP dots -> Numerator
        self.play(
            TransformFromCopy(tp_dots, num_text),
            run_time=1
        )
        self.play(Create(div_line))
        # Visual Logic: All dots -> Denominator
        self.play(
            TransformFromCopy(all_pred_dots, den_group),
            run_time=1
        )
        # Emphasis: False Alarms
        # Narration: "High precision means minimizing false alarms."
        rect_fp = SurroundingRectangle(den_fp, color=BLUE, buff=0.1)
        self.play(
            Create(rect_fp),
            fp_dots.animate.scale(1.2).set_color(BLUE_A), # Highlight the visual dots too
            run_time=1.5
        )
        self.wait(2)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 15.188
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
