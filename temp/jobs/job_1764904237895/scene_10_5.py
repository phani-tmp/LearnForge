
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
        # Scene: SLO 10: Model Evaluation Metrics - Part 5 (Recall Importance)
        # Duration: ~14 seconds
        # 1. SETUP: COLORS AND STYLES
        # ---------------------------------------------------------
        sepsis_color = RED
        healthy_color = GREEN
        warning_color = YELLOW
        text_color = WHITE
        scale_color = BLUE_D
        # 2. CREATE OBJECTS: MISSED DIAGNOSIS (False NEGATIVE)
        # ---------------------------------------------------------
        # A dot representing a diabetic patient with sepsis
        patient_dot = Circle(radius=0.3, color=sepsis_color, fill_opacity=1)
        patient_dot.move_to(LEFT * 3)
        patient_label = Text("Actual: Sepsis", font_size=24, color=sepsis_color)
        patient_label.next_to(patient_dot, UP)
        # A 'bin' representing the model's prediction (Incorrectly Healthy)
        prediction_bin = Square(side_length=1.5, color=healthy_color, fill_opacity=0.2)
        prediction_bin.move_to(ORIGIN)
        bin_label = Text("Predicted: Healthy", font_size=20, color=healthy_color)
        bin_label.next_to(prediction_bin, DOWN)
        # The Warning Symbol (Triangle + Exclamation)
        warning_tri = Triangle(color=warning_color, fill_opacity=1).scale(0.8)
        warning_mark = Text("!", font_size=60, color=BLACK).move_to(warning_tri.get_center() + DOWN * 0.1)
        warning_symbol = VGroup(warning_tri, warning_mark).move_to(ORIGIN)
        warning_text = Text("Missed Diagnosis (FN)", font_size=24, color=warning_color)
        warning_text.next_to(warning_symbol, UP)
        # Grouping for initial animation
        initial_group = VGroup(patient_dot, patient_label, prediction_bin, bin_label)
        # 3. CREATE OBJECTS: PRECISION VS RECALL SCALE
        # ---------------------------------------------------------
        # Fulcrum
        fulcrum = Triangle(color=GREY, fill_opacity=1).scale(0.3)
        fulcrum.move_to(DOWN * 1.5)
        # Beam
        beam = Line(start=LEFT * 3, end=RIGHT * 3, stroke_width=8, color=scale_color)
        beam.next_to(fulcrum, UP, buff=0)
        # Pans/Labels
        # Precision on Left, Recall on Right
        label_precision = Text("Precision", font_size=28).next_to(beam.get_start(), UP)
        label_recall = Text("Recall", font_size=28, weight="BOLD").next_to(beam.get_end(), UP)
        scale_group = VGroup(fulcrum, beam, label_precision, label_recall)
        # 4. CREATE OBJECTS: FINAL CONCLUSION
        # ---------------------------------------------------------
        final_text_1 = Text("High Recall", font_size=36, color=BLUE)
        final_text_2 = Text("=", font_size=36)
        final_text_3 = Text("Fewer Missed Diagnoses", font_size=36, color=GREEN)
        final_message = VGroup(final_text_1, final_text_2, final_text_3).arrange(RIGHT, buff=0.2)
        final_message.to_edge(UP, buff=1.0)
        # 5. ANIMATION SEQUENCE
        # ---------------------------------------------------------
        # Segment 1: The Missed Case (0s - 5s)
        # "In the context of this study..."
        self.play(
            FadeIn(patient_dot),
            Write(patient_label),
            Create(prediction_bin),
            Write(bin_label),
            run_time=2
        )
        # Move patient into the "Healthy" bin (False Negative)
        self.play(
            patient_dot.animate.move_to(prediction_bin.get_center()),
            run_time=1.5
        )
        # "...Recall is often the most critical metric."
        # Transform the error into a warning symbol
        self.play(
            ReplacementTransform(VGroup(patient_dot, prediction_bin), warning_symbol),
            FadeOut(patient_label),
            FadeOut(bin_label),
            FadeIn(warning_text),
            run_time=1.5
        )
        self.wait(0.5)
        # Segment 2: The Balance Scale (5s - 10s)
        # "A low Recall score means the model is missing early signs..."
        self.play(
            FadeOut(warning_symbol),
            FadeOut(warning_text),
            FadeIn(scale_group),
            run_time=1.5
        )
        # Animate the scale tipping towards Recall (Right side goes down, Left goes up)
        # We calculate the rotation manually to keep text upright-ish or just rotate group
        # For visual clarity, we rotate the beam and move texts to new endpoints
        rotation_angle = -20 * DEGREES # Clockwise (Right down)
        self.play(
            Rotate(beam, angle=rotation_angle, about_point=beam.get_center()),
            label_precision.animate.move_to(beam.get_center() + (LEFT * 3 * 0.94) + (UP * 1.5)), # Approx trig for visual
            label_recall.animate.move_to(beam.get_center() + (RIGHT * 3 * 0.94) + (DOWN * 0.5)).scale(1.2), # Emphasize Recall
            run_time=2.5
        )
        self.wait(0.5)
        # Segment 3: Conclusion (10s - 14.132s)
        # "...severe, life-threatening consequences."
        self.play(
            scale_group.animate.scale(0.7).to_edge(DOWN, buff=0.5),
            Write(final_message),
            run_time=2
        )
        # Highlight "Fewer Missed Diagnoses"
        self.play(
            final_text_3.animate.set_color(YELLOW),
            Indicate(final_text_3),
            run_time=2
        )
        self.wait(0.132)
        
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
