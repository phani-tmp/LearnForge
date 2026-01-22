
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
        # Create the hospital bed scene
        bed_frame = Rectangle(width=4, height=0.5, color=GREY, fill_opacity=1)
        bed_legs_1 = Line(bed_frame.get_corner(DL), bed_frame.get_corner(DL) + DOWN*1, color=GREY, stroke_width=5)
        bed_legs_2 = Line(bed_frame.get_corner(DR), bed_frame.get_corner(DR) + DOWN*1, color=GREY, stroke_width=5)
        mattress = Rectangle(width=4, height=0.3, color=WHITE, fill_opacity=1).next_to(bed_frame, UP, buff=0)
        # Patient details
        pillow = Rectangle(width=0.8, height=0.4, color=WHITE).next_to(mattress.get_corner(UL), DR, buff=0.1).shift(RIGHT*0.1)
        patient_head = Circle(radius=0.35, color=GREY_A, fill_opacity=1).next_to(pillow, RIGHT, buff=-0.1)
        blanket = Rectangle(width=2.8, height=0.5, color=TEAL, fill_opacity=1).next_to(patient_head, RIGHT, buff=-0.1).align_to(mattress, DOWN)
        blanket_curve = ArcBetweenPoints(blanket.get_corner(UL), blanket.get_corner(UR), angle=-PI/6, color=TEAL, fill_opacity=1).shift(UP*0.25) # Give volume to blanket
        # Group bed elements
        hospital_bed = VGroup(bed_legs_1, bed_legs_2, bed_frame, mattress, pillow, patient_head, blanket).to_edge(DL, buff=1).shift(UP*0.5)
        # Create Calendar
        cal_bg = Rectangle(width=1.5, height=1.8, color=WHITE, fill_opacity=1)
        cal_header = Rectangle(width=1.5, height=0.5, color=RED, fill_opacity=1).align_to(cal_bg, UP)
        cal_header_text = Text("OCT", font_size=24, color=WHITE).move_to(cal_header)
        day_tracker = ValueTracker(1)
        day_text = Text("1", font_size=48, color=BLACK).move_to(cal_bg.get_center() + DOWN*0.2)
        calendar_group = VGroup(cal_bg, cal_header, cal_header_text, day_text).next_to(hospital_bed, UP, buff=0.5)
        # Create Graph Axes (Right side)
        axes_origin = DOWN*2 + RIGHT*1
        x_axis = Arrow(axes_origin, axes_origin + RIGHT*5, color=WHITE, buff=0)
        y_axis = Arrow(axes_origin, axes_origin + UP*5, color=WHITE, buff=0)
        x_label = Text("Time (Days)", font_size=20).next_to(x_axis, DOWN)
        y_label = Text("Morbidity Risk", font_size=20).next_to(y_axis, LEFT).rotate(PI/2)
        axes_group = VGroup(x_axis, y_axis, x_label, y_label)
        # The Curve (Exponential increase)
        # Replaced QuadraticBezier with manually generated points to fix NameError
        curve_start = axes_origin
        curve_end = axes_origin + RIGHT*4.5 + UP*4.5
        # Generate points for y = x^2 scaled to fit the start/end points
        curve_points = [
            axes_origin + RIGHT * (4.5 * t / 20) + UP * (4.5 * (t / 20)**2)
            for t in range(21)
        ]
        risk_curve = VMobject(color=RED, stroke_width=4).set_points_smoothly(curve_points)
        # Animation Sequence ----------------------------------------------------------
        # 1. Setup Scene (2s)
        self.play(
            FadeIn(hospital_bed, shift=UP),
            FadeIn(calendar_group, shift=DOWN),
            FadeIn(axes_group, shift=LEFT),
            run_time=2
        )
        # 2. Animate Time Passing and Risk Increasing (6s)
        # Narration: "The consequence... prolonged stays... higher morbidity."
        # Updater for the calendar day
        def update_day(mob):
            val = int(day_tracker.get_value())
            new_text = Text(str(val), font_size=48, color=BLACK).move_to(cal_bg.get_center() + DOWN*0.2)
            mob.become(new_text)
        day_text.add_updater(update_day)
        self.play(
            day_tracker.animate.set_value(30), # Simulate 30 days
            Create(risk_curve),
            run_time=6,
            rate_func=linear
        )
        day_text.remove_updater(update_day)
        # 3. Highlight the Consequence (3.8s)
        # Show a warning label at the top of the graph
        warning_label = Text("High Complication Rate", font_size=24, color=RED).next_to(risk_curve.get_end(), LEFT)
        warning_box = SurroundingRectangle(warning_label, color=RED, buff=0.1)
        self.play(
            Write(warning_label),
            Create(warning_box),
            run_time=1.5
        )
        # Flash the warning to emphasize "drastically higher rate"
        self.play(
            Flash(warning_box, color=RED, line_length=0.2),
            run_time=1
        )
        self.wait(1.3)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 11.804
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
