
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
        # Setup: Patient and Hospital Bed (Geometric Primitives)
        # Bed Frame
        bed_frame = Line(start=LEFT * 4 + DOWN * 2, end=RIGHT * 2 + DOWN * 2, stroke_width=6, color=GREY)
        bed_leg_1 = Line(start=LEFT * 3.5 + DOWN * 2, end=LEFT * 3.5 + DOWN * 3.5, stroke_width=4, color=GREY)
        bed_leg_2 = Line(start=RIGHT * 1.5 + DOWN * 2, end=RIGHT * 1.5 + DOWN * 3.5, stroke_width=4, color=GREY)
        pillow = RoundedRectangle(width=1.2, height=0.6, corner_radius=0.3, color=WHITE, fill_opacity=0.8)
        pillow.move_to(LEFT * 3 + DOWN * 1.6)
        # Patient Silhouette (Head and blanket-covered body)
        patient_head = Circle(radius=0.4, color=BLUE_C, fill_opacity=1)
        patient_head.next_to(pillow, UP, buff=0.1).shift(RIGHT * 0.2)
        patient_body = Arc(radius=3, start_angle=10*DEGREES, angle=160*DEGREES, color=BLUE_E)
        patient_body_fill = VGroup(
            Line(LEFT*3 + DOWN*2, RIGHT*2 + DOWN*2, color=BLUE_E, stroke_width=1), # Base
            Arc(radius=2.5, start_angle=0, angle=PI, color=BLUE_E).scale(0.6).stretch(2.5, 0) # Blanket curve
        )
        patient_body_fill = RoundedRectangle(width=4.5, height=1.2, corner_radius=0.4, color=BLUE_E, fill_opacity=0.9)
        patient_body_fill.move_to(LEFT * 0.5 + DOWN * 1.4)
        # Grouping Scene 1 Elements
        scene_geometry = VGroup(bed_frame, bed_leg_1, bed_leg_2, pillow, patient_body_fill, patient_head)
        # Animation 1: Show Patient (0s - 5s)
        self.play(Create(bed_frame), Create(bed_leg_1), Create(bed_leg_2))
        self.play(FadeIn(pillow), FadeIn(patient_body_fill), FadeIn(patient_head))
        self.wait(2)
        # Setup: Diabetes Indicators (Top Right)
        # Geometric representation of Glucose (Hexagon) and Blood (Drop)
        glucose_hex = RegularPolygon(n=6, color=WHITE, stroke_width=4).scale(0.6)
        drop_base = Circle(radius=0.2, color=RED, fill_opacity=1).move_to(glucose_hex.get_center() + DOWN*0.1)
        drop_tip = Triangle(color=RED, fill_opacity=1).scale(0.25).move_to(glucose_hex.get_center() + UP*0.15)
        blood_drop = VGroup(drop_base, drop_tip)
        diabetes_icon = VGroup(glucose_hex, blood_drop).to_corner(UR).shift(LEFT * 1 + DOWN * 0.5)
        diabetes_text = Text("Diabetes Risk", font_size=24, color=WHITE).next_to(diabetes_icon, DOWN)
        # Animation 2: Diabetes Context (5s - 9s)
        self.play(
            Create(glucose_hex),
            FadeIn(blood_drop),
            Write(diabetes_text),
            run_time=2
        )
        self.wait(2)
        # Setup: Warning Indicators (Wound/Sepsis)
        # Target area on the patient body
        target_spot = patient_body_fill.get_right() + LEFT * 1.5
        wound_highlight = Dot(point=target_spot, color=RED, radius=0.15)
        # Pulsing Rings
        ring_1 = Circle(radius=0.3, color=RED, stroke_width=3).move_to(target_spot)
        ring_2 = Circle(radius=0.6, color=RED, stroke_width=2).move_to(target_spot)
        # Labels
        # Note: Using Text() instead of Text() as requested
        line_pointer = Line(start=target_spot, end=target_spot + UP * 2 + RIGHT * 1, color=RED)
        label_infection = Text("Wound Infection", font_size=28, color=RED).next_to(line_pointer.get_end(), UP)
        label_sepsis = Text("Sepsis", font_size=28, color=RED).next_to(label_infection, UP)
        warning_group = VGroup(wound_highlight, ring_1, ring_2, line_pointer, label_infection, label_sepsis)
        # Animation 3: Complications (9s - 15.5s)
        self.play(FadeIn(wound_highlight))
        self.play(
            Create(line_pointer),
            Write(label_infection),
            Create(ring_1),
            run_time=1.5
        )
        # Pulse effect
        self.play(
            Transform(ring_1, ring_2), # Expand ring
            FadeIn(ring_2), # Show second ring
            Write(label_sepsis),
            wound_highlight.animate.scale(1.2).set_color(RED_A),
            run_time=2
        )
        # Final emphasis pulse
        self.play(
            Indicate(label_infection, color=RED),
            Indicate(label_sepsis, color=RED),
            Flash(target_spot, color=RED, line_length=0.2, num_lines=8),
            run_time=2
        )
        self.wait(1)
        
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
