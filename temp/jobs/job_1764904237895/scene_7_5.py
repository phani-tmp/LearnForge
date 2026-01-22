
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
        # Scene: SLO 7: Understanding the Random Forest Classifier Algorithm - Part 5
        # Theme: Medical AI Application (DiabCompSepsAI)
        # Duration: ~16 seconds
        # 1. SETUP BACKGROUND & PATIENT
        # Schematic hospital bed and patient silhouette
        bed_frame = RoundedRectangle(width=3, height=1, corner_radius=0.2, color=GREY).move_to(LEFT * 4 + DOWN * 1.5)
        bed_legs = VGroup(
            Line(bed_frame.get_corner(DL), bed_frame.get_corner(DL) + DOWN * 0.5),
            Line(bed_frame.get_corner(DR), bed_frame.get_corner(DR) + DOWN * 0.5)
        ).set_color(GREY)
        bed = VGroup(bed_frame, bed_legs)
        # Patient Silhouette (Geometric)
        head = Circle(radius=0.4, color=WHITE, fill_opacity=0.2).next_to(bed_frame, UP, buff=0.2)
        body = RoundedRectangle(width=1.2, height=1.5, corner_radius=0.4, color=WHITE, fill_opacity=0.2).next_to(head, DOWN, buff=0)
        # Adjust body to look like lying down slightly or sitting up
        body.rotate(10 * DEGREES)
        head.shift(RIGHT * 0.1)
        patient_group = VGroup(bed, head, body)
        # 2. CREATE MEDICAL VARIABLES (ICONS)
        # Glucose (Sugar Drop)
        drop_base = Circle(radius=0.2, color=BLUE, fill_opacity=0.8)
        drop_tip = Triangle(color=BLUE, fill_opacity=0.8).scale(0.2).move_to(drop_base.get_top() + UP * 0.05)
        glucose_icon = VGroup(drop_base, drop_tip).move_to(patient_group.get_center() + UP * 1.5 + LEFT * 1)
        glucose_label = Text("Glucose", font_size=16, color=BLUE).next_to(glucose_icon, UP, buff=0.1)
        glucose_group = VGroup(glucose_icon, glucose_label)
        # Heart Rate (Heart with Pulse)
        heart_shape = VGroup(
            Circle(radius=0.15, color=RED, fill_opacity=0.8).move_to(LEFT * 0.15),
            Circle(radius=0.15, color=RED, fill_opacity=0.8).move_to(RIGHT * 0.15),
            Triangle(color=RED, fill_opacity=0.8).rotate(180*DEGREES).scale(0.35).move_to(DOWN * 0.15)
        ).move_to(patient_group.get_center() + UP * 1.5 + RIGHT * 1)
        heart_label = Text("Vitals", font_size=16, color=RED).next_to(heart_shape, UP, buff=0.1)
        heart_group = VGroup(heart_shape, heart_label)
        # Surgical History (Clipboard)
        clipboard = Rectangle(width=0.4, height=0.5, color=YELLOW, fill_opacity=0.8)
        lines = VGroup(*[Line(LEFT*0.1, RIGHT*0.1, color=BLACK).move_to(clipboard.get_center() + UP*0.1 - DOWN*i*0.1) for i in range(3)])
        history_icon = VGroup(clipboard, lines).move_to(patient_group.get_center() + UP * 2.5)
        history_label = Text("History", font_size=16, color=YELLOW).next_to(history_icon, UP, buff=0.1)
        history_group = VGroup(history_icon, history_label)
        # 3. RANDOM FOREST LOGIC BLOCK
        rf_box = Rectangle(width=3.5, height=2.5, color=GREEN, fill_opacity=0.1).move_to(ORIGIN)
        rf_title = Text("Random Forest", font_size=20, color=GREEN).next_to(rf_box, UP)
        rf_label = Text("DiabCompSepsAI", font_size=16, color=GREY).next_to(rf_box, DOWN)
        # Internal Trees (Schematic)
        tree_nodes = VGroup()
        for i in range(3):
            t_base = Triangle(color=GREEN_A, fill_opacity=0.5).scale(0.3)
            t_base.move_to(rf_box.get_center() + LEFT * (1 - i) * 0.8 + DOWN*0.2)
            tree_nodes.add(t_base)
        rf_internals = VGroup(rf_box, rf_title, rf_label, tree_nodes)
        # 4. ALERT NOTIFICATION
        alert_box = RoundedRectangle(width=4, height=1.2, corner_radius=0.2, color=RED, fill_opacity=0.9)
        alert_text = Text("⚠ Early Detection:\nSepsis Risk High", font_size=24, color=WHITE, line_spacing=1.2)
        alert_group = VGroup(alert_box, alert_text).move_to(RIGHT * 4)
        # ANIMATION SEQUENCE
        # Intro: Patient and Context (3s)
        self.play(FadeIn(patient_group), run_time=1.5)
        self.play(
            FadeIn(glucose_group, shift=UP),
            FadeIn(heart_group, shift=UP),
            FadeIn(history_group, shift=UP),
            run_time=1.5
        )
        # Process: Variables flow into Logic Block (5s)
        self.play(Create(rf_internals), run_time=1.5)
        # Create copies for flow
        flow_glucose = glucose_icon.copy()
        flow_heart = heart_shape.copy()
        flow_history = history_icon.copy()
        self.play(
            flow_glucose.animate.move_to(rf_box.get_left()),
            flow_heart.animate.move_to(rf_box.get_left()),
            flow_history.animate.move_to(rf_box.get_left()),
            run_time=1.5
        )
        self.remove(flow_glucose, flow_heart, flow_history) # They enter the box
        # Processing visualization (Filtering noise)
        # Create "noise" dots that fade out, and "signal" dots that stay
        noise_dots = VGroup(*[Dot(color=GREY, radius=0.05).move_to(rf_box.get_center() + np.random.rand(3)*0.5) for _ in range(10)])
        signal_dots = VGroup(*[Dot(color=RED, radius=0.08).move_to(rf_box.get_center()) for _ in range(3)])
        self.play(FadeIn(noise_dots), FadeIn(signal_dots), run_time=0.5)
        self.play(
            noise_dots.animate.scale(0).set_opacity(0), # Noise filtered
            signal_dots.animate.arrange(RIGHT, buff=0.2).move_to(rf_box.get_right() + LEFT*0.5), # Signal organized
            tree_nodes.animate.set_color(GREEN_E), # Trees working
            run_time=2.0
        )
        # Result: Alert Generation (4s)
        self.play(
            ReplacementTransform(signal_dots, alert_group),
            run_time=1.5
        )
        # Pulse the alert to emphasize urgency
        self.play(
            alert_group.animate.scale(1.1),
            rate_func=there_and_back,
            run_time=0.5
        )
        # Hold final state (Approx 3.7s remaining)
        self.wait(3.764)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 15.764
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
