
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
        # Create Axes for ROC Curve
        # Removed 'include_numbers=True' to avoid LaTeX dependency (DecimalNumber/Text)
        axes = Axes(
            x_range=[0, 1.1, 0.2],
            y_range=[0, 1.1, 0.2],
            axis_config={"font_size": 20},
            x_length=5.5,
            y_length=5.5,
            tips=False
        ).to_edge(LEFT, buff=1.0)
        # Manually create axis numbers using Text to avoid LaTeX
        axis_labels = VGroup()
        for i in range(6):
            val = round(i * 0.2, 1)
            # X-axis number
            x_num = Text(str(val), font_size=16).next_to(axes.c2p(val, 0), DOWN, buff=0.2)
            axis_labels.add(x_num)
            # Y-axis number
            y_num = Text(str(val), font_size=16).next_to(axes.c2p(0, val), LEFT, buff=0.2)
            axis_labels.add(y_num)
        # Labels (No LaTeX, using Text)
        x_label = Text("False Positive Rate (1 - Specificity)", font_size=20).next_to(axes.x_axis, DOWN, buff=0.5)
        y_label = Text("True Positive Rate (Sensitivity)", font_size=20).rotate(90 * DEGREES).next_to(axes.y_axis, LEFT, buff=0.5)
        labels = VGroup(x_label, y_label, axis_labels)
        # Create the ROC Curve (High performance curve)
        # Using a power function x^(1/5) to represent a high AUC
        roc_function = lambda x: x**(0.2)
        roc_curve = axes.plot(roc_function, x_range=[0, 1], color=BLUE, stroke_width=4)
        # Create the Area under the curve
        area = axes.get_area(roc_curve, x_range=(0, 1), color=BLUE, opacity=0.3)
        # AUC Score Counter Setup
        # Replaced DecimalNumber with ValueTracker and Text to avoid LaTeX errors
        score_label = Text("AUC Score:", font_size=36, color=WHITE).to_edge(UR, buff=1.5).shift(DOWN * 0.5)
        score_tracker = ValueTracker(0)
        score_val = always_redraw(lambda: Text(f"{score_tracker.get_value():.2f}", font_size=48, color=YELLOW).next_to(score_label, RIGHT))
        # Stamp Setup
        stamp_text = Text("Clinically Validated", font_size=60, color=GREEN, weight=BOLD)
        stamp_border = Rectangle(width=stamp_text.width + 0.5, height=stamp_text.height + 0.5, color=GREEN, stroke_width=8)
        stamp = VGroup(stamp_border, stamp_text).move_to(ORIGIN).rotate(15 * DEGREES).set_opacity(0)
        # Animation Sequence
        # 1. Setup Scene (Fast) - 0s to 2.5s
        self.play(Create(axes), Write(labels), run_time=1.5)
        self.play(Create(roc_curve), run_time=1.0)
        # 2. Flash Area and Counter - 2.5s to 7.5s
        # "For the DiabCompSepsAI study, a high AUC score confirms..."
        self.play(
            FadeIn(area),
            Write(score_label),
            FadeIn(score_val),
            run_time=1.0
        )
        # Flash effect: Brighten the area significantly then settle
        # Count up to 0.92 simultaneously using ValueTracker
        self.play(
            area.animate.set_color(YELLOW).set_opacity(0.6),
            score_tracker.animate.set_value(0.92),
            run_time=2.0
        )
        self.play(
            area.animate.set_color(BLUE).set_opacity(0.4),
            run_time=1.0
        )
        # 3. Hold for Narration - 7.5s to 11.5s
        # "...proves the system can reliably predict postoperative risks..."
        self.wait(4.0)
        # 4. Stamp Effect - 11.5s to 12.5s
        # "...validating the study's clinical potential."
        stamp.set_opacity(1)
        stamp.scale(2.0) # Start large
        self.play(
            ScaleInPlace(stamp, 0.5), # Slam down to normal size
            FadeIn(stamp),
            run_time=0.5,
            rate_func=rush_into
        )
        self.play(
            Indicate(stamp, color=GREEN, scale_factor=1.1),
            run_time=0.5
        )
        # 5. Final Hold to fill time - 12.5s to 15.86s
        self.wait(3.36)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 15.86
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
