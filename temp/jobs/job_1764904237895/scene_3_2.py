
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
        # PRE-SCENE SETUP:
        # The previous scene ended with a silhouette of a patient and red warning indicators.
        # We recreate this state instantly to begin the transition.
        # 1. SETUP OBJECTS
        # Create the patient silhouette (Abstract geometric style)
        head = Circle(radius=0.5, color=GREY_C, fill_opacity=0.5).shift(UP * 0.5)
        body = RoundedRectangle(corner_radius=0.4, height=2.5, width=1.8, color=GREY_C, fill_opacity=0.5).shift(DOWN * 1.5)
        patient = VGroup(head, body).move_to(DOWN * 0.5)
        # Create the "Previous Scene" Warning Indicators (Red Exclamation Marks)
        # These represent the complications mentioned before
        warn_1 = Text("!", font_size=60, color=RED).move_to(head.get_center() + RIGHT * 0.8)
        warn_2 = Text("!", font_size=60, color=RED).move_to(body.get_center() + LEFT * 0.8 + UP * 0.5)
        warn_3 = Text("!", font_size=60, color=RED).move_to(body.get_center() + RIGHT * 0.5 + DOWN * 0.5)
        warnings = VGroup(warn_1, warn_2, warn_3)
        self.add(patient, warnings)
        # 2. ANIMATION: THE DIGITAL SCAN (0s - 4.0s)
        # Narration: "To address this critical gap..."
        # Create a vertical scanning beam
        scan_line = Line(UP * 4, DOWN * 4, stroke_width=5, color=BLUE_C)
        scan_glow = Rectangle(height=8, width=0.5, fill_color=BLUE, fill_opacity=0.3, stroke_opacity=0)
        scan_glow.next_to(scan_line, LEFT, buff=0)
        scanner = VGroup(scan_line, scan_glow).move_to(LEFT * 5)
        # Patient turns Blue (Healthy/Monitored) as scanner passes
        patient_target = patient.copy().set_color(BLUE_D).set_fill(opacity=0.3)
        # Scan Animation
        self.play(
            scanner.animate.move_to(RIGHT * 5),
            # Warnings shrink and disappear as if resolved/detected
            Transform(warnings, VGroup(
                Dot(color=BLUE, radius=0).move_to(warn_1),
                Dot(color=BLUE, radius=0).move_to(warn_2),
                Dot(color=BLUE, radius=0).move_to(warn_3)
            )),
            # Patient transforms to "AI integrated" blue version
            Transform(patient, patient_target),
            run_time=3.5,
            rate_func=linear
        )
        self.play(FadeOut(scanner), run_time=0.5)
        # 3. ANIMATION: TEXT ASSEMBLY (4.0s - 8.0s)
        # Narration: "...researchers introduced DiabCompSepsAI."
        title_text = Text("DiabCompSepsAI", font_size=48, weight="BOLD", color=BLUE)
        title_text.to_edge(UP, buff=1.0)
        subtitle_text = Text("Integrated AI Model", font_size=32, color=GREY_B)
        subtitle_text.next_to(title_text, DOWN, buff=0.3)
        # Tech-style appearance
        self.play(
            Write(title_text),
            run_time=2.0
        )
        self.play(
            FadeIn(subtitle_text, shift=UP * 0.2),
            run_time=1.5
        )
        # 4. ANIMATION: DIGITAL SHIELD (8.0s - 14.276s)
        # Narration: "...specifically engineered for the early detection and prediction..."
        # Create a Hexagonal Shield around the patient
        shield = RegularPolygon(n=6, color=BLUE_A, stroke_width=3)
        shield.scale(2.2).move_to(patient.get_center())
        shield.set_fill(BLUE, opacity=0.1)
        # Rotating dashed ring for "processing" effect
        ring = Circle(radius=2.5, color=BLUE_E, stroke_width=2).move_to(patient.get_center())
        # Manim doesn't have DashedCircle by default in all versions, using visual trick or standard Line
        # We will use a standard circle but rotate a group of dashes if needed, 
        # but for simplicity/reliability, we use a standard thin circle rotating.
        # Labels for the shield's function
        label_detect = Text("Early Detection", font_size=24, color=TEAL).next_to(shield, LEFT, buff=0.5)
        label_predict = Text("Prediction", font_size=24, color=TEAL).next_to(shield, RIGHT, buff=0.5)
        # Shield forms
        self.play(
            Create(shield),
            FadeIn(shield, target_position=shield.get_center()), # Glow effect
            run_time=2.0
        )
        # Labels appear and shield pulses
        self.play(
            Write(label_detect),
            Write(label_predict),
            shield.animate.set_stroke(width=6, opacity=1).set_fill(opacity=0.2),
            run_time=2.0
        )
        # Final hold to fill time to 14.276s
        # Current time used: 3.5 + 0.5 + 2.0 + 1.5 + 2.0 + 2.0 = 11.5s
        # Remaining: ~2.7s
        self.play(
            shield.animate.scale(1.05).set_stroke(opacity=0.8),
            run_time=1.3
        )
        self.play(
            shield.animate.scale(1/1.05).set_stroke(opacity=1),
            run_time=1.476
        )
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 14.276
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
