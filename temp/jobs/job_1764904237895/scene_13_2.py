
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
        # Create the Patient Silhouette (Geometric abstraction)
        head = Circle(radius=0.5, color=WHITE, fill_opacity=0.5).move_to(UP * 1.5)
        torso = RoundedRectangle(corner_radius=0.2, height=2.5, width=1.2, color=WHITE, fill_opacity=0.5).next_to(head, DOWN, buff=0.1)
        arm_l = RoundedRectangle(corner_radius=0.1, height=2.0, width=0.3, color=WHITE, fill_opacity=0.5).next_to(torso, LEFT, buff=0.1).align_to(torso, UP)
        arm_r = RoundedRectangle(corner_radius=0.1, height=2.0, width=0.3, color=WHITE, fill_opacity=0.5).next_to(torso, RIGHT, buff=0.1).align_to(torso, UP)
        leg_l = RoundedRectangle(corner_radius=0.1, height=2.5, width=0.35, color=WHITE, fill_opacity=0.5).next_to(torso, DOWN, buff=0.1).align_to(torso, LEFT)
        leg_r = RoundedRectangle(corner_radius=0.1, height=2.5, width=0.35, color=WHITE, fill_opacity=0.5).next_to(torso, DOWN, buff=0.1).align_to(torso, RIGHT)
        patient_body = VGroup(head, torso, arm_l, arm_r, leg_l, leg_r)
        patient_body.move_to(ORIGIN)
        # --- Icon 1: Glucose Meter (HbA1c) ---
        meter_body = RoundedRectangle(corner_radius=0.1, height=1.5, width=1.0, color=BLUE, fill_opacity=0.8)
        meter_screen = Rectangle(height=0.5, width=0.8, color=BLACK, fill_opacity=1).shift(UP * 0.3)
        drop_shape = Triangle(color=RED, fill_opacity=1).scale(0.15).rotate(PI).shift(DOWN * 0.3)
        label_hba1c = Text("HbA1c", font_size=20, color=BLUE).next_to(meter_body, DOWN)
        glucose_icon = VGroup(meter_body, meter_screen, drop_shape, label_hba1c).move_to(LEFT * 4 + UP * 1.5)
        # --- Icon 2: Weight Scale (BMI) ---
        scale_body = Square(side_length=1.5, color=TEAL, fill_opacity=0.8)
        scale_window = Arc(radius=0.5, start_angle=0, angle=PI, color=WHITE).shift(UP*0.1)
        scale_needle = Line(ORIGIN, UP*0.4, color=RED).shift(UP*0.1).rotate(PI/4)
        label_bmi = Text("BMI", font_size=20, color=TEAL).next_to(scale_body, DOWN)
        bmi_icon = VGroup(scale_body, scale_window, scale_needle, label_bmi).move_to(LEFT * 4 + DOWN * 1.5)
        # --- Icon 3: Surgical Clock (Duration) ---
        clock_circle = Circle(radius=0.75, color=YELLOW, fill_opacity=0.8)
        hand_hour = Line(ORIGIN, UP*0.4, color=BLACK, stroke_width=4)
        hand_minute = Line(ORIGIN, RIGHT*0.5, color=BLACK, stroke_width=4)
        label_time = Text("Duration", font_size=20, color=YELLOW).next_to(clock_circle, DOWN)
        clock_icon = VGroup(clock_circle, hand_hour, hand_minute, label_time).move_to(RIGHT * 4)
        # --- Initial Scene Setup ---
        # Narration: "In the context of DiabCompSepsAI..."
        self.play(FadeIn(patient_body), run_time=2)
        self.wait(1)
        # --- Identifying Indicators ---
        # Narration: "...identifying specific clinical indicators—such as HbA1c levels..."
        self.play(
            FadeIn(glucose_icon, shift=RIGHT),
            run_time=1.5
        )
        # Narration: "...BMI..."
        self.play(
            FadeIn(bmi_icon, shift=RIGHT),
            run_time=1.5
        )
        # Narration: "...or surgical duration..."
        self.play(
            FadeIn(clock_icon, shift=LEFT),
            run_time=1.5
        )
        self.wait(1)
        # --- Highlighting Risk Driver ---
        # Narration: "...that most strongly signal a risk of sepsis or wound infection."
        # Action: Glucose meter pulses red and enlarges, others fade slightly
        # Create a glowing effect for the glucose meter
        glow = meter_body.copy().set_color(RED).set_stroke(width=8, opacity=0.5)
        self.play(
            glucose_icon.animate.scale(1.3).set_color(RED),
            FadeIn(glow),
            bmi_icon.animate.set_opacity(0.3),
            clock_icon.animate.set_opacity(0.3),
            patient_body.animate.set_opacity(0.3),
            run_time=2
        )
        # Pulse animation
        self.play(
            glow.animate.scale(1.2).set_opacity(0),
            rate_func=linear,
            run_time=1
        )
        # Final Text indicating high risk
        risk_text = Text("High Risk Driver", font_size=24, color=RED).next_to(glucose_icon, UP)
        self.play(Write(risk_text))
        self.wait(4.0) # Complete the ~15.6s duration
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 15.596
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
