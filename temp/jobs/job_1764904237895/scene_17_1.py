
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
        # Scene: Clinical Workflow: From Data Input to Real-Time Prediction - Part 1
        # Duration: ~15 seconds
        # 1. SETUP: GEOMETRY & OBJECTS
        # ---------------------------------------------------------
        # Patient Bed (Stylized)
        bed_rect = Rectangle(width=3.5, height=0.8, color=GREY_B, fill_color=GREY_D, fill_opacity=0.5)
        bed_legs = VGroup(
            Line(bed_rect.get_corner(DL), bed_rect.get_corner(DL) + DOWN*0.5),
            Line(bed_rect.get_corner(DR), bed_rect.get_corner(DR) + DOWN*0.5)
        )
        bed_pillow = Rectangle(width=0.8, height=0.4, color=WHITE, fill_opacity=0.8).move_to(bed_rect.get_left() + RIGHT*0.6 + UP*0.2)
        # Patient Silhouette
        patient_head = Circle(radius=0.3, color=BLUE_E, fill_opacity=1).next_to(bed_pillow, UP, buff=0.1)
        patient_body = Ellipse(width=2.5, height=0.6, color=BLUE_E, fill_opacity=1).next_to(patient_head, RIGHT, buff=-0.1).shift(DOWN*0.2)
        patient_group = VGroup(bed_legs, bed_rect, bed_pillow, patient_body, patient_head).shift(DL * 1.5 + LEFT * 1.5)
        # Monitors (Vital Signs)
        monitor_stand = Line(DOWN*1.5, UP*1.5, color=GREY).next_to(patient_group, UP, buff=0).shift(RIGHT*0.5)
        monitor_base = Line(LEFT, RIGHT, color=GREY).move_to(monitor_stand.get_bottom())
        # HR Monitor (Top)
        monitor_hr_box = RoundedRectangle(corner_radius=0.1, width=1.8, height=1.0, color=GREY_A, fill_color=BLACK, fill_opacity=1)
        monitor_hr_box.move_to(monitor_stand.get_top() + LEFT * 1.2)
        text_hr_label = Text("HR (bpm)", font_size=14, color=RED).move_to(monitor_hr_box.get_top() + DOWN*0.2)
        text_hr_val = Text("72", font_size=32, color=RED).move_to(monitor_hr_box.get_center() + DOWN*0.1)
        monitor_hr = VGroup(monitor_hr_box, text_hr_label, text_hr_val)
        # Glucose Monitor (Bottom)
        monitor_glu_box = RoundedRectangle(corner_radius=0.1, width=1.8, height=1.0, color=GREY_A, fill_color=BLACK, fill_opacity=1)
        monitor_glu_box.next_to(monitor_hr_box, DOWN, buff=0.2)
        text_glu_label = Text("Glucose", font_size=14, color=YELLOW).move_to(monitor_glu_box.get_top() + DOWN*0.2)
        text_glu_val = Text("140", font_size=32, color=YELLOW).move_to(monitor_glu_box.get_center() + DOWN*0.1)
        monitor_glu = VGroup(monitor_glu_box, text_glu_label, text_glu_val)
        full_monitor_station = VGroup(monitor_stand, monitor_base, monitor_hr, monitor_glu)
        # Connect monitor to patient
        wires = VGroup(
            Line(monitor_hr_box.get_right(), patient_body.get_center(), stroke_width=2, color=GREY_C, stroke_opacity=0.5),
            Line(monitor_glu_box.get_right(), patient_body.get_center(), stroke_width=2, color=GREY_C, stroke_opacity=0.5)
        )
        # Database / EHR Icon (Right side)
        db_cyl_1 = Ellipse(width=1.5, height=0.5, color=BLUE, fill_color=BLUE_E, fill_opacity=0.5)
        db_cyl_2 = db_cyl_1.copy().shift(UP*0.4)
        db_cyl_3 = db_cyl_2.copy().shift(UP*0.4)
        db_cyl_4 = db_cyl_3.copy().shift(UP*0.4)
        db_sides = VGroup(
            Line(db_cyl_1.get_left(), db_cyl_4.get_left(), color=BLUE),
            Line(db_cyl_1.get_right(), db_cyl_4.get_right(), color=BLUE)
        )
        db_label = Text("EHR", font_size=24, color=WHITE).move_to(VGroup(db_cyl_1, db_cyl_4).get_center())
        database_icon = VGroup(db_cyl_1, db_cyl_2, db_cyl_3, db_cyl_4, db_sides, db_label).shift(RIGHT * 4)
        # Data Paths
        path_hr = Line(monitor_hr_box.get_right(), database_icon.get_left(), color=RED_E, stroke_opacity=0.3)
        path_glu = Line(monitor_glu_box.get_right(), database_icon.get_left(), color=YELLOW_E, stroke_opacity=0.3)
        # 2. ANIMATION SEQUENCE
        # ---------------------------------------------------------
        # Scene Start: Show Bedside (0s - 3s)
        self.play(
            FadeIn(patient_group, shift=UP),
            Create(full_monitor_station),
            Create(wires),
            run_time=2
        )
        # Animate changing values (Simulating continuous stream) (3s - 6s)
        val_hr_2 = Text("75", font_size=32, color=RED).move_to(text_hr_val.get_center())
        val_glu_2 = Text("142", font_size=32, color=YELLOW).move_to(text_glu_val.get_center())
        val_hr_3 = Text("71", font_size=32, color=RED).move_to(text_hr_val.get_center())
        self.play(
            Transform(text_hr_val, val_hr_2),
            Transform(text_glu_val, val_glu_2),
            run_time=1.5
        )
        self.play(
            Transform(text_hr_val, val_hr_3),
            run_time=1.5
        )
        # Reveal Database and Connection (6s - 9s)
        self.play(
            Create(database_icon),
            Create(path_hr),
            Create(path_glu),
            run_time=2
        )
        # Data Flow Animation (9s - 14s)
        # Create small packets
        packet_hr = Dot(color=RED).move_to(path_hr.get_start())
        packet_glu = Dot(color=YELLOW).move_to(path_glu.get_start())
        packet_lab = Square(side_length=0.2, color=GREEN, fill_opacity=1).move_to(path_glu.get_start() + DOWN*0.5)
        # Lab results text appearing briefly
        lab_text = Text("Lab Results", font_size=16, color=GREEN).next_to(packet_lab, DOWN)
        self.play(FadeIn(packet_hr), FadeIn(packet_glu), FadeIn(packet_lab), FadeIn(lab_text), run_time=1)
        # Move packets to DB
        self.play(
            MoveAlongPath(packet_hr, path_hr),
            MoveAlongPath(packet_glu, path_glu),
            MoveAlongPath(packet_lab, Line(packet_lab.get_center(), database_icon.get_bottom())),
            FadeOut(lab_text),
            run_time=3,
            rate_func=linear
        )
        # Absorb into DB
        self.play(
            FadeOut(packet_hr),
            FadeOut(packet_glu),
            FadeOut(packet_lab),
            database_icon.animate.scale(1.1).set_color(BLUE_A),
            run_time=0.5
        )
        self.play(
            database_icon.animate.scale(1/1.1).set_color(BLUE),
            run_time=0.5
        )
        # Hold final state (Total ~15s)
        self.wait(1)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 15.164
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
