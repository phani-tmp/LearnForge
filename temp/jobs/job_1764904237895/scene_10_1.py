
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
        # 1. SETUP OBJECTS
        # -----------------------------------------
        # Colors
        col_normal = BLUE
        col_sepsis = RED
        col_model = GREEN
        # Create Patient Population (Dots)
        # 12 Patients: 8 Normal (Blue), 4 Sepsis (Red)
        patients = VGroup()
        patient_statuses = ['n']*8 + ['s']*4
        random.seed(42) # Fixed seed for reproducibility
        random.shuffle(patient_statuses)
        for status in patient_statuses:
            color = col_normal if status == 'n' else col_sepsis
            dot = Circle(radius=0.15, color=color, fill_opacity=0.8, stroke_width=1)
            # Tag the dot for later sorting
            dot.status = status 
            patients.add(dot)
        # Arrange initially at top
        patients.arrange_in_grid(rows=2, buff=0.2).to_edge(UP, buff=1.0)
        # Create Random Forest Classifier Icon
        # A box with a simple tree structure inside
        rf_box = RoundedRectangle(corner_radius=0.2, width=3.5, height=2.0, color=WHITE)
        # Simple tree drawing
        root = Dot(point=UP*0.5, radius=0.08, color=col_model)
        branch_l = Line(root.get_center(), root.get_center() + DL*0.6 + LEFT*0.2, color=col_model)
        branch_r = Line(root.get_center(), root.get_center() + DR*0.6 + RIGHT*0.2, color=col_model)
        leaf_l = Dot(point=branch_l.get_end(), radius=0.08, color=col_model)
        leaf_r = Dot(point=branch_r.get_end(), radius=0.08, color=col_model)
        rf_label = Text("Random Forest\nClassifier", font_size=20).next_to(root, DOWN, buff=0.8)
        classifier_icon = VGroup(rf_box, root, branch_l, branch_r, leaf_l, leaf_r, rf_label)
        classifier_icon.move_to(ORIGIN)
        # Labels for the zones
        # Left Zone (Predicted No Complication)
        zone_left_rect = Rectangle(width=6, height=3, color=GREY, fill_opacity=0.1).to_corner(DL)
        lbl_pred_norm = Text("Predicted:\nNo Complication", font_size=20, color=col_normal).next_to(zone_left_rect, DOWN, buff=0.1).shift(UP*0.5)
        # Right Zone (Predicted Complication)
        zone_right_rect = Rectangle(width=6, height=3, color=GREY, fill_opacity=0.1).to_corner(DR)
        lbl_pred_seps = Text("Predicted:\nComplication", font_size=20, color=col_sepsis).next_to(zone_right_rect, DOWN, buff=0.1).shift(UP*0.5)
        # Label for "Actual"
        lbl_actual = Text("Actual Outcome\n(Indicated by Color)", font_size=18, slant=ITALIC).to_edge(UP, buff=0.2)
        # 2. ANIMATION SEQUENCE (Total ~17s)
        # -----------------------------------------
        # [0-4s] Intro: Show Patients and Model
        self.play(
            FadeIn(patients, shift=DOWN),
            FadeIn(classifier_icon, shift=UP),
            run_time=2
        )
        self.play(Write(lbl_actual), run_time=1.5)
        self.wait(0.5)
        # [4-12s] Sorting Process
        # Move patients into the model, then to their respective zones
        # Define targets
        target_left = zone_left_rect.get_center()
        target_right = zone_right_rect.get_center()
        anims = []
        # We will simulate the model working by moving dots
        # Note: To show "Evaluation Metrics" later, we usually need some errors (False Positives/Negatives).
        # For this "Part 1" intro, we will show 1 error to make it realistic.
        # One Blue (Normal) will accidentally go to the Sepsis pile (False Positive).
        error_index = 0 
        blue_count = 0
        for i, dot in enumerate(patients):
            # Move to center (processing)
            path_to_model = dot.animate.move_to(classifier_icon.get_center()).set_opacity(0.5)
            # Determine final destination
            is_normal = (dot.status == 'n')
            # Introduce 1 error for realism (A normal patient predicted as sepsis)
            if is_normal:
                blue_count += 1
                if blue_count == 4: # Arbitrary choice
                    final_pos = target_right + np.array([random.uniform(-1, 1), random.uniform(-0.5, 0.5), 0])
                else:
                    final_pos = target_left + np.array([random.uniform(-1, 1), random.uniform(-0.5, 0.5), 0])
            else:
                # Sepsis patients go to right
                final_pos = target_right + np.array([random.uniform(-1, 1), random.uniform(-0.5, 0.5), 0])
            path_to_bin = dot.animate.move_to(final_pos).set_opacity(1)
            # Chain the animation: Enter model -> Wait -> Exit to bin
            # We use lag_ratio in the play call, so we just append the sequence here
            anims.append(Succession(path_to_model, Wait(0.1), path_to_bin))
        self.play(
            AnimationGroup(*anims, lag_ratio=0.1),
            FadeIn(zone_left_rect),
            FadeIn(zone_right_rect),
            run_time=6
        )
        # [12-17s] Labels and Conclusion
        # Show the prediction labels
        self.play(
            Write(lbl_pred_norm),
            Write(lbl_pred_seps),
            run_time=2
        )
        # Highlight the comparison
        # Draw an arrow from "Actual" to a dot, and "Predicted" to the box
        arrow_actual = Arrow(start=lbl_actual.get_bottom(), end=patients[0].get_top(), color=GREY, buff=0.1)
        self.play(Create(arrow_actual), run_time=1)
        # Final pause to absorb the split screen
        self.wait(2)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 16.964
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
