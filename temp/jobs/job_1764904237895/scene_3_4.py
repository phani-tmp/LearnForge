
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
        # Create the split screen line
        split_line = Line(UP * 3.5, DOWN * 3.5, color=WHITE)
        # --- LEFT SIDE: REACTIVE ---
        # Setup Label
        reactive_text = Text("Reactive", color=GREY).scale(0.8)
        reactive_text.move_to(LEFT * 3.5 + UP * 2.5)
        # Setup Clock (Symbolizing wait/delay)
        clock_circle = Circle(radius=0.6, color=GREY).move_to(LEFT * 3.5 + UP * 1)
        clock_hand = Line(clock_circle.get_center(), clock_circle.get_top(), color=GREY)
        clock_hand.set_stroke(width=4)
        clock_group = VGroup(clock_circle, clock_hand)
        # Setup Patient (Starts Neutral, turns Red/Sick)
        patient_reactive = Circle(radius=0.4, color=WHITE, fill_opacity=0.5).move_to(LEFT * 3.5 + DOWN * 1)
        patient_reactive_label = Text("Patient", color=WHITE).scale(0.4).next_to(patient_reactive, DOWN)
        reactive_group = VGroup(reactive_text, clock_group, patient_reactive, patient_reactive_label)
        # --- RIGHT SIDE: PROACTIVE ---
        # Setup Label
        proactive_text = Text("Proactive", color=GREEN).scale(0.8)
        proactive_text.move_to(RIGHT * 3.5 + UP * 2.5)
        # Setup Alert (Symbolizing speed)
        alert_triangle = Triangle(color=GREEN).scale(0.6).move_to(RIGHT * 3.5 + UP * 1)
        alert_mark = Text("!", color=GREEN).scale(0.8).move_to(alert_triangle.get_center() + DOWN * 0.1)
        alert_group = VGroup(alert_triangle, alert_mark)
        # Setup Patient (Starts Neutral, turns Green/Recovered)
        patient_proactive = Circle(radius=0.4, color=WHITE, fill_opacity=0.5).move_to(RIGHT * 3.5 + DOWN * 1)
        patient_proactive_label = Text("Patient", color=WHITE).scale(0.4).next_to(patient_proactive, DOWN)
        proactive_group = VGroup(proactive_text, alert_group, patient_proactive, patient_proactive_label)
        # --- ANIMATION SEQUENCE (0s - 14.42s) ---
        # 1. Establish Split Screen (0s - 3s)
        self.play(Create(split_line), run_time=1)
        self.play(
            FadeIn(reactive_group),
            FadeIn(proactive_group),
            run_time=2
        )
        # 2. Animate Concepts (3s - 8s)
        # Left: Clock spins slowly, Patient turns RED (Morbidity)
        # Right: Alert flashes, Patient turns GREEN (Survival)
        self.play(
            Rotate(clock_hand, angle=-2 * PI, about_point=clock_circle.get_center(), rate_func=linear, run_time=4),
            patient_reactive.animate.set_color(RED),
            Flash(alert_group, color=GREEN, line_length=0.2, flash_radius=1.0, run_time=1),
            patient_proactive.animate.set_color(GREEN),
            run_time=4
        )
        self.wait(1)
        # 3. Transition to Graph (8s - 14.42s)
        # Clear screen for the result
        full_scene_group = VGroup(split_line, reactive_group, proactive_group)
        # Create Graph Elements
        axes = VGroup(
            Line(DL * 2 + LEFT, DL * 2 + RIGHT * 5, color=WHITE), # X axis
            Line(DL * 2 + LEFT, UP * 2 + LEFT, color=WHITE)       # Y axis
        )
        graph_arrow = Arrow(
            start=DL * 2 + LEFT, 
            end=UR * 2 + RIGHT, 
            color=GREEN, 
            buff=0.1, 
            stroke_width=6, 
            max_tip_length_to_length_ratio=0.15
        )
        graph_label = Text("Survival Rates", color=GREEN).scale(0.8).next_to(graph_arrow.get_end(), UP)
        morbidity_label = Text("Morbidity", color=RED).scale(0.6).move_to(DL * 2 + RIGHT * 4 + DOWN * 0.5)
        down_arrow = Arrow(start=RIGHT * 4 + DOWN * 1, end=RIGHT * 4 + DOWN * 2, color=RED)
        # Transform
        self.play(
            FadeOut(full_scene_group),
            Create(axes),
            run_time=1.5
        )
        self.play(
            GrowArrow(graph_arrow),
            Write(graph_label),
            run_time=2
        )
        self.play(
            FadeIn(morbidity_label),
            GrowArrow(down_arrow),
            run_time=2
        )
        self.wait(1)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 14.42
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
