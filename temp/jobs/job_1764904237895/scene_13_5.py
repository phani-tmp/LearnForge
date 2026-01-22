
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
        # Create the Doctor character (Geometric representation)
        doc_head = Circle(radius=0.35, color=WHITE, fill_opacity=1)
        doc_body = RoundedRectangle(corner_radius=0.2, height=1.2, width=0.9, color=BLUE_E, fill_opacity=1)
        doc_body.next_to(doc_head, DOWN, buff=0)
        # Simple stethoscope representation
        steth = Arc(radius=0.4, start_angle=PI, angle=-PI, color=GREY_A).move_to(doc_body.get_top())
        doctor = VGroup(doc_body, doc_head, steth).shift(LEFT * 3)
        # Create the Tablet with Chart
        tablet_frame = RoundedRectangle(corner_radius=0.1, height=1.0, width=1.2, color=GREY_C, fill_opacity=1)
        tablet_screen = Rectangle(height=0.8, width=1.0, color=BLACK, fill_opacity=1).move_to(tablet_frame)
        # Chart bars inside tablet
        bar1 = Line(start=DOWN*0.3, end=DOWN*0.1, color=RED, stroke_width=6).move_to(tablet_screen).shift(LEFT*0.3)
        bar2 = Line(start=DOWN*0.3, end=UP*0.1, color=YELLOW, stroke_width=6).move_to(tablet_screen)
        bar3 = Line(start=DOWN*0.3, end=UP*0.25, color=GREEN, stroke_width=6).move_to(tablet_screen).shift(RIGHT*0.3)
        tablet_chart = VGroup(tablet_frame, tablet_screen, bar1, bar2, bar3)
        tablet_chart.next_to(doctor, RIGHT, buff=0.5)
        # Create the Patient in Bed
        bed_frame = RoundedRectangle(corner_radius=0.1, width=3.5, height=1.2, color=GREY, fill_opacity=0.3)
        pillow = Circle(radius=0.25, color=WHITE, fill_opacity=1).move_to(bed_frame.get_left() + RIGHT*0.5 + UP*0.2)
        patient_head = Circle(radius=0.25, color=GREY_A, fill_opacity=1).move_to(pillow)
        blanket = Rectangle(width=2.5, height=0.8, color=TEAL_E, fill_opacity=1)
        blanket.align_to(bed_frame, RIGHT).align_to(bed_frame, DOWN)
        patient_group = VGroup(bed_frame, pillow, patient_head, blanket).to_edge(DR).shift(UP*1.5)
        # Create the Shield Icon
        shield_shape = Polygon(
            UL, UR, DOWN*1.5,
            color=BLUE, fill_opacity=0.4, stroke_color=BLUE_A, stroke_width=4
        ).scale(0.6)
        shield_cross_v = Line(UP*0.5, DOWN*0.5, color=WHITE, stroke_width=6)
        shield_cross_h = Line(LEFT*0.5, RIGHT*0.5, color=WHITE, stroke_width=6)
        shield = VGroup(shield_shape, shield_cross_v, shield_cross_h).move_to(patient_group.get_center() + UP)
        # Text Elements
        txt_insight = Text("Actionable Insight", font_size=32, color=YELLOW).to_edge(UP)
        txt_protect = Text("Proactive Intervention", font_size=32, color=GREEN).next_to(txt_insight, DOWN)
        # ANIMATION SEQUENCE
        # 1. Setup Scene: Doctor analyzing tablet (0s - 3s)
        self.play(
            FadeIn(doctor),
            Create(tablet_chart),
            run_time=1.5
        )
        # Animate bars growing to emphasize "Key Drivers"
        self.play(
            bar3.animate.scale(1.2),
            bar1.animate.set_color(RED_E),
            run_time=1.5
        )
        # 2. Transition: Doctor moves to patient (3s - 7s)
        # Narration: "...moves beyond simple prediction..."
        self.play(
            FadeIn(patient_group),
            FadeOut(tablet_chart, shift=DOWN),
            Write(txt_insight),
            run_time=1.5
        )
        # Doctor moves to bedside
        self.play(
            doctor.animate.next_to(patient_group, LEFT, buff=0.5),
            run_time=2.0
        )
        # 3. Action: Shield Appears (7s - 10s)
        # Narration: "...empowering medical teams to prioritize specific interventions..."
        self.play(
            FadeIn(shield, shift=DOWN),
            Transform(txt_insight, txt_protect), # Transform text to new concept
            run_time=1.5
        )
        # Pulse the shield to show activity/protection
        self.play(
            shield.animate.scale(1.1).set_opacity(0.8),
            run_time=1.0
        )
        self.play(
            shield.animate.scale(1/1.1).set_opacity(0.4),
            run_time=0.5
        )
        # 4. Final Hold (10s - 12.7s)
        # Narration: "...for the most vulnerable diabetic patients."
        # Subtle breathing animation for patient
        self.play(
            blanket.animate.stretch_to_fit_height(0.85),
            run_time=1.5
        )
        self.play(
            blanket.animate.stretch_to_fit_height(0.8),
            run_time=1.264
        )
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 12.764
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
