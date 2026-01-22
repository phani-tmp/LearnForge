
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
        # 1. Header and Setup
        # Title of the metric
        header = Text("Recall (Sensitivity)", font_size=40, color=YELLOW).to_edge(UP)
        self.play(Write(header), run_time=1)
        # Create population of "Actual Sick" patients (10 dots)
        # Using a grid: 2 rows of 5
        # Indices 0-4 (Row 1), 5-9 (Row 2)
        dots = VGroup(*[Dot(radius=0.2, color=RED) for _ in range(10)])
        dots.arrange_in_grid(rows=2, cols=5, buff=0.6).shift(UP * 0.5)
        # Label for the initial group
        label_actual = Text("Actual Sick Patients", font_size=24, color=RED).next_to(dots, UP)
        self.play(
            FadeIn(dots),
            Write(label_actual),
            run_time=1.5
        )
        self.wait(0.5)
        # 2. Model Detection Simulation
        # Define TP (Detected) and FN (Missed) groups based on indices
        # TP: First 7 dots (indices 0-6)
        # FN: Last 3 dots (indices 7-9)
        tp_group = VGroup(*dots[:7])
        fn_group = VGroup(*dots[7:])
        # Visualise Model Selection
        selection_box = SurroundingRectangle(tp_group, color=BLUE, buff=0.2)
        label_model = Text("Model Detected", font_size=20, color=BLUE).next_to(selection_box, DOWN)
        self.play(
            Create(selection_box),
            Write(label_model),
            run_time=1.5
        )
        # Change color of detected dots to GREEN (True Positives)
        # Missed dots stay RED (False Negatives)
        self.play(
            tp_group.animate.set_color(GREEN),
            run_time=1
        )
        # 3. Separation and Definitions
        # Move TP left and FN right to clearly distinguish them
        self.play(
            FadeOut(label_actual),
            FadeOut(selection_box),
            FadeOut(label_model),
            tp_group.animate.shift(LEFT * 2.5 + DOWN * 0.5),
            fn_group.animate.shift(RIGHT * 2.5 + DOWN * 0.5),
            run_time=1.5
        )
        # Labels for the split groups
        label_tp = Text("True Positives", font_size=20, color=GREEN).next_to(tp_group, UP)
        label_fn = Text("False Negatives", font_size=20, color=RED).next_to(fn_group, UP)
        label_missed = Text("(Missed Cases)", font_size=16, color=RED).next_to(label_fn, DOWN)
        self.play(
            Write(label_tp),
            Write(label_fn),
            Write(label_missed),
            run_time=1.5
        )
        # 4. Formula Construction
        # Position: Bottom center
        recall_label = Text("Recall =", font_size=32, color=WHITE).shift(DOWN * 2.5 + LEFT * 2)
        # Fraction components
        num_text = Text("True Positives", font_size=24, color=GREEN)
        denom_text = Text("True Positives + False Negatives", font_size=24, color=WHITE)
        fraction_line = Line(LEFT, RIGHT, color=WHITE)
        fraction_line.set_length(denom_text.width + 0.5)
        # Assemble fraction
        fraction = VGroup(num_text, fraction_line, denom_text).arrange(DOWN, buff=0.15)
        fraction.next_to(recall_label, RIGHT)
        # Animate Formula Appearance
        self.play(Write(recall_label), run_time=0.5)
        # Numerator comes from TP label
        self.play(
            TransformFromCopy(label_tp, num_text),
            Create(fraction_line),
            run_time=1
        )
        # Denominator represents the whole initial group (TP + FN)
        # Highlight both groups then write denominator
        self.play(
            Indicate(tp_group, color=WHITE, scale_factor=1.1),
            Indicate(fn_group, color=WHITE, scale_factor=1.1),
            Write(denom_text),
            run_time=2
        )
        # 5. Final Emphasis on "Missed" (Recall's purpose)
        self.play(
            Indicate(label_fn, color=RED, scale_factor=1.5),
            Indicate(label_missed, color=RED, scale_factor=1.5),
            Indicate(fn_group, color=RED, scale_factor=1.2),
            run_time=2
        )
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 14.78
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
