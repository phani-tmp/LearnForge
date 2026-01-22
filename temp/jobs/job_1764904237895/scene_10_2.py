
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
        # Scene: SLO 10: Model Evaluation Metrics: Defining Accuracy, Precision, and Recall - Part 2
        # Duration: Approx 15.5 seconds
        # Visuals: Patient grid, Checkmarks, Accuracy Formula, Percentage Bar
        # Create a grid of patients
        patients = VGroup()
        rows = 4
        cols = 5
        total_patients = rows * cols
        # Define logic: 
        # 0-9 are Sick (Red), 10-19 are Healthy (Blue)
        # We want 80% accuracy (16/20 correct)
        # Correct Sick (TP): 8
        # Correct Healthy (TN): 8
        # Incorrect Sick (FN): 2
        # Incorrect Healthy (FP): 2
        # Manually mapped for a semi-random look in the grid
        # Format: (is_sick, is_correct)
        patient_data = [
            (True, True), (False, True), (True, True), (False, True), (True, False),
            (False, True), (True, True), (False, False), (True, True), (False, True),
            (True, True), (False, True), (True, False), (False, True), (True, True),
            (False, False), (True, True), (False, True), (True, True), (False, True)
        ]
        # 1. Build the Patient Grid
        for i in range(total_patients):
            is_sick, is_correct = patient_data[i]
            # Visual representation of a patient (Circle)
            color = RED if is_sick else BLUE
            patient_body = Circle(radius=0.3, color=color, fill_opacity=0.6).set_stroke(color=color, width=2)
            # Group for the patient slot
            patient_group = VGroup(patient_body)
            patients.add(patient_group)
        # Arrange in a grid
        patients.arrange_in_grid(rows=rows, cols=cols, buff=0.5)
        patients.move_to(ORIGIN)
        # 2. Prepare Checkmarks (for correct predictions)
        checkmarks = VGroup()
        for i in range(total_patients):
            is_sick, is_correct = patient_data[i]
            patient_loc = patients[i].get_center()
            if is_correct:
                # Create a checkmark shape
                check_line1 = Line(LEFT * 0.15 + UP * 0.1, DOWN * 0.15, color=GREEN).set_stroke(width=6)
                check_line2 = Line(DOWN * 0.15, RIGHT * 0.2 + UP * 0.25, color=GREEN).set_stroke(width=6)
                check = VGroup(check_line1, check_line2)
                check.move_to(patient_loc)
                checkmarks.add(check)
            else:
                # Add an invisible placeholder to keep indexing simple if needed, 
                # but for animation we just won't add anything to the group to be animated.
                pass
        # 3. Prepare Formula Elements (Text objects, no LaTeX)
        numerator_text = Text("True Positives + True Negatives", font_size=24, color=WHITE)
        denominator_text = Text("Total Patients", font_size=24, color=WHITE)
        fraction_line = Line(LEFT, RIGHT).match_width(numerator_text).set_stroke(width=2)
        formula_group = VGroup(numerator_text, fraction_line, denominator_text)
        formula_group.arrange(DOWN, buff=0.15)
        equals_text = Text("= Accuracy", font_size=28, color=YELLOW)
        full_formula = VGroup(formula_group, equals_text).arrange(RIGHT, buff=0.3)
        # 4. Prepare Accuracy Bar
        bar_width = 4
        bar_height = 0.5
        bar_outline = Rectangle(width=bar_width, height=bar_height, color=WHITE).set_stroke(width=2)
        # 80% fill
        fill_width = bar_width * 0.8
        bar_fill = Rectangle(width=fill_width, height=bar_height, color=GREEN, fill_opacity=1).set_stroke(width=0)
        bar_fill.align_to(bar_outline, LEFT)
        # Create a tracker for the fill animation
        bar_fill_anim = Rectangle(width=0.01, height=bar_height, color=GREEN, fill_opacity=1).set_stroke(width=0)
        bar_fill_anim.align_to(bar_outline, LEFT)
        pct_text = Text("80%", font_size=24).next_to(bar_outline, RIGHT)
        bar_group = VGroup(bar_outline, bar_fill_anim, pct_text)
        # --- ANIMATION SEQUENCE ---
        # Segment 1: Intro Grid (0s - 3s)
        self.play(
            FadeIn(patients, lag_ratio=0.1),
            run_time=2.5
        )
        self.wait(0.5)
        # Segment 2: Checkmarks (3s - 6s)
        # "It simply calculates the percentage of total predictions the model got correct"
        self.play(
            ShowIncreasingSubsets(checkmarks),
            run_time=2.5
        )
        self.wait(0.5)
        # Segment 3: Shift and Formula (6s - 11s)
        # Move grid to left to make space
        self.play(
            patients.animate.scale(0.7).to_edge(LEFT, buff=1),
            checkmarks.animate.scale(0.7).to_edge(LEFT, buff=1), # Manually matching the patient shift
            run_time=1.5
        )
        # Position formula on the right
        full_formula.next_to(patients, RIGHT, buff=1)
        self.play(
            Write(numerator_text),
            Create(fraction_line),
            Write(denominator_text),
            run_time=2.0
        )
        self.play(
            Write(equals_text),
            run_time=1.0
        )
        # Segment 4: Accuracy Bar (11s - 15.5s)
        bar_group.next_to(full_formula, DOWN, buff=1)
        self.play(
            Create(bar_outline),
            run_time=1.0
        )
        # Animate the bar filling up
        self.play(
            Transform(bar_fill_anim, bar_fill),
            FadeIn(pct_text),
            run_time=3.0
        )
        self.wait(0.476) # Padding to hit exactly ~15.5s
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 15.476
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
