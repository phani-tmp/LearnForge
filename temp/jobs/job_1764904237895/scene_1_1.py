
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
        # Helper function for silhouette
        def create_patient_silhouette(color):
            head = Circle(radius=0.6, color=color, fill_opacity=0.5, fill_color=color)
            body = RoundedRectangle(corner_radius=0.5, height=2.5, width=2.0, color=color, fill_opacity=0.5, fill_color=color)
            body.next_to(head, DOWN, buff=0.1)
            return VGroup(head, body)
        # Titles
        title = Text("Postoperative Recovery: Biological Stress", font_size=36)
        title.to_edge(UP)
        # Split Screen Line
        divider = Line(UP * 3, DOWN * 3, color=WHITE)
        # Left Side: Standard Patient
        standard_patient = create_patient_silhouette(BLUE)
        standard_patient.move_to(LEFT * 3.5)
        std_label = Text("Standard Patient", font_size=24, color=BLUE).next_to(standard_patient, DOWN)
        # Right Side: Diabetic Patient
        diabetic_patient = create_patient_silhouette(YELLOW)
        diabetic_patient.move_to(RIGHT * 3.5)
        dia_label = Text("Diabetic Patient", font_size=24, color=YELLOW).next_to(diabetic_patient, DOWN)
        # Surgical Sites (Incision lines)
        # Accessing VGroup elements by index [1] for body
        incision_left = Line(LEFT*0.3, RIGHT*0.3, color=RED).move_to(standard_patient[1].get_center() + UP*0.5)
        incision_right = Line(LEFT*0.3, RIGHT*0.3, color=RED).move_to(diabetic_patient[1].get_center() + UP*0.5)
        # Animation Sequence
        # ------------------
        # 1. Setup Scene (2s)
        self.play(Write(title), Create(divider), run_time=1)
        self.play(
            FadeIn(standard_patient, shift=RIGHT),
            FadeIn(std_label, shift=UP),
            FadeIn(diabetic_patient, shift=LEFT),
            FadeIn(dia_label, shift=UP),
            run_time=1.5
        )
        # 2. The Surgery (Incision) (2s)
        self.play(
            Create(incision_left),
            Create(incision_right),
            run_time=1.5
        )
        self.wait(0.5)
        # 3. The Divergence (8s)
        # Visualizing "Normal Healing" on Left (Gentle Blue Glow)
        healing_glow = Circle(radius=0.5, color=BLUE, fill_opacity=0.2).move_to(incision_left)
        # Visualizing "Stress" on Right (Red Pulses)
        # Helper circle for Broadcast effect (ripples)
        pulse_source = Circle(radius=0.4, color=RED, stroke_width=4).move_to(incision_right)
        # Text for complications
        storm_text = Text("High Glucose Impact", font_size=20, color=RED)
        storm_text.next_to(incision_right, UP, buff=1.0)
        self.play(
            FadeIn(healing_glow, run_time=2),
            FadeIn(storm_text),
            # Pulse 1
            Broadcast(pulse_source, focal_point=incision_right.get_center(), n_mobs=3, run_time=2),
        )
        # Intensify the diabetic side
        stress_lines = VGroup()
        for i in range(6):
            angle = i * (360/6) * DEGREES
            line = Line(ORIGIN, UP*0.6, color=RED)
            line.rotate(angle)
            line.move_to(incision_right.get_center())
            # Shift outwards so the line starts near the center
            line.shift(line.get_vector() * 0.5) 
            stress_lines.add(line)
        self.play(
            # Pulse 2
            Broadcast(pulse_source, focal_point=incision_right.get_center(), n_mobs=3, run_time=1.5),
            Create(stress_lines, lag_ratio=0.5),
            # Standard patient stabilizes
            standard_patient.animate.set_color(GREEN),
            incision_left.animate.set_color(GREEN),
            run_time=2
        )
        # Final chaotic pulse on right
        self.play(
            Broadcast(pulse_source, focal_point=incision_right.get_center(), n_mobs=5, run_time=2),
            Wiggle(stress_lines, scale_value=1.2),
            Wiggle(storm_text),
            diabetic_patient.animate.set_color(RED), # Visualizing systemic stress
            run_time=3
        )
        self.wait(1)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 12.044
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
