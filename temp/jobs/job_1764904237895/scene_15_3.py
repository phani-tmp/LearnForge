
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
        # Scene: SLO 15: Secondary Risk Factors - Age and Immunity
        # Duration: ~16 seconds
        # 1. Setup Patient Silhouette (Geometric Style)
        head = Circle(radius=0.6, color=WHITE, fill_opacity=0.2, stroke_width=4)
        head.move_to(LEFT * 3 + UP * 1.5)
        body = RoundedRectangle(
            corner_radius=0.4, 
            width=1.8, 
            height=2.8, 
            color=WHITE, 
            fill_opacity=0.2, 
            stroke_width=4
        )
        body.next_to(head, DOWN, buff=0.1)
        patient = VGroup(head, body)
        # 2. Setup Biological Clock (Overlay on body)
        clock_face = Circle(radius=0.6, color=BLUE, stroke_width=4)
        clock_face.move_to(body.get_center() + UP * 0.5)
        # Hands
        hour_hand = Line(ORIGIN, UP * 0.3, color=BLUE_A, stroke_width=4)
        hour_hand.move_to(clock_face.get_center(), aligned_edge=DOWN)
        minute_hand = Line(ORIGIN, UP * 0.45, color=BLUE_B, stroke_width=3)
        minute_hand.move_to(clock_face.get_center(), aligned_edge=DOWN)
        clock_group = VGroup(clock_face, hour_hand, minute_hand)
        # 3. Setup Immunity Shield
        # Using a pentagon shape to represent a shield
        shield = RegularPolygon(n=5, color=GREEN, fill_opacity=0.3, stroke_width=6)
        shield.scale(2.8)
        shield.rotate(PI) # Point down
        shield.move_to(patient.get_center())
        shield_text = Text("Immunity Shield", font_size=24, color=GREEN)
        shield_text.next_to(shield, UP, buff=0.2)
        shield_group = VGroup(shield, shield_text)
        # 4. Data Tags (Right side)
        panel_header = Text("Patient Profile", font_size=36, color=GREY_B)
        panel_header.to_corner(UR).shift(LEFT * 1)
        age_label_start = Text("Age: 35", font_size=42, color=WHITE)
        age_label_start.next_to(patient, RIGHT, buff=2).shift(UP * 0.5)
        risk_label_start = Text("Risk: Low", font_size=42, color=GREEN)
        risk_label_start.next_to(age_label_start, DOWN, buff=0.5)
        # Target states for animation
        age_label_end = Text("Age: 75", font_size=42, color=YELLOW)
        age_label_end.move_to(age_label_start.get_center())
        risk_label_end = Text("Risk: Elevated", font_size=42, color=RED)
        risk_label_end.move_to(risk_label_start.get_center())
        # ANIMATION SEQUENCE ----------------------------------------------------------
        # Segment 1: Intro (0-4s)
        # "Patient age serves as a vital demographic variable..."
        self.play(
            FadeIn(patient, shift=RIGHT),
            Create(clock_group),
            Write(panel_header),
            Write(age_label_start),
            Write(risk_label_start),
            run_time=3
        )
        self.wait(1)
        # Segment 2: Shield Appearance (4-8s)
        # "...acting as a proxy for physiological reserve and immune system function."
        self.play(
            FadeIn(shield),
            Write(shield_text),
            shield.animate.set_fill(opacity=0.3),
            run_time=3
        )
        self.wait(1)
        # Segment 3: Aging Process (8-13s)
        # "As age increases, the model calculates a higher susceptibility..."
        # Clock spins, Age updates, Shield weakens
        self.play(
            # Spin hands
            Rotate(hour_hand, angle=-2 * PI * 2, about_point=clock_face.get_center(), rate_func=linear),
            Rotate(minute_hand, angle=-2 * PI * 24, about_point=clock_face.get_center(), rate_func=linear),
            # Update Age Text
            ReplacementTransform(age_label_start, age_label_end),
            # Weaken Shield (Shrink and fade)
            shield.animate.scale(0.7).set_stroke(opacity=0.3).set_fill(opacity=0.1),
            FadeOut(shield_text),
            run_time=5
        )
        # Segment 4: Risk Update (13-16s)
        # "...to complications due to naturally slower healing rates."
        self.play(
            ReplacementTransform(risk_label_start, risk_label_end),
            Flash(risk_label_end, color=RED, line_length=0.2),
            run_time=2
        )
        self.wait(1)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 16.028
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
