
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

class MyScene(ThreeDScene):
    def construct(self):
        # NO HEADER - Handled by UI
        
        # --- PREMIUM STYLE CONFIG ---
        self.camera.background_color = "#0f172a" # Dark Slate (SaaS Look)
        Text.set_default(font="Arial", color=WHITE) # Sans-Serif Default
        
        # Style Constants (Available to AI)
        PRIMARY = "#3b82f6"   # Vibrant Blue
        SECONDARY = "#10b981" # Emerald Green
        ACCENT = "#8b5cf6"    # Violet
        TEXT_COLOR = "#f8fafc" # Off-white

        
        # Main Content
                # ---------------------------------------------------------
        # ASSETS SETUP
        # ---------------------------------------------------------
        # 1. The Paper (Yellow)
        paper = Rectangle(height=6, width=5, fill_color=YELLOW, fill_opacity=0.6, stroke_color=GOLD)
        # 2. The Brush
        handle = Rectangle(height=2, width=0.2, fill_color=GREY_BROWN, fill_opacity=1, stroke_width=0)
        bristles = Rectangle(height=0.4, width=0.3, fill_color=GREY, fill_opacity=1, stroke_width=0)
        bristles.next_to(handle, DOWN, buff=0)
        # Create a tip point for tracking
        tip_point = Vector(DOWN, length=0.1).set_opacity(0).next_to(bristles, DOWN, buff=0)
        brush = VGroup(handle, bristles, tip_point)
        # ORIGIN the brush tip at ORIGIN for easier path following logic
        brush.move_to(ORIGIN)
        brush_shift = brush.get_center() - tip_point.get_center()
        brush.shift(brush_shift) 
        # 3. The Flower Pattern (Rose Curve)
        # r = 1.5 * cos(4 * theta)
        flower_curve = ParametricFunction(
            lambda t: np.array([
                1.5 * np.cos(4 * t) * np.cos(t),
                1.5 * np.cos(4 * t) * np.sin(t),
                0
            ]),
            t_range=[0, 2 * PI],
            color=RED,
            stroke_width=10
        )
        # ---------------------------------------------------------
        # ANIMATION SEQUENCE
        # ---------------------------------------------------------
        # PART 1: Introduction & Painting (0s - 10s)
        # Narration: "Oka brush ni sabbu neellalo munchi..."
        self.play(FadeIn(paper), run_time=1)
        # Move brush to start of curve
        start_point = flower_curve.points[0]
        self.play(brush.animate.move_to(start_point + brush_shift), run_time=1)
        # Draw the flower
        # Narration: "...yellow paper mida oka puvvu bomma geeyandi..."
        self.play(
            Create(flower_curve, rate_func=linear),
            MoveAlongPath(brush, flower_curve, rate_func=linear),
            run_time=8
        )
        # Move brush away
        self.play(FadeOut(brush), run_time=1)
        # PART 2: Split Screen Transition (10s - 12s)
        # Narration: "Meere ashcharya potharu!..."
        art_group = VGroup(paper, flower_curve)
        self.play(
            art_group.animate.scale(0.7).to_edge(LEFT),
            run_time=2
        )
        # PART 3: Chemistry Explanation (12s - 22s)
        # Narration: "Enduku ala jarigindi? Soap lo 'Base' untundi..."
        # Molecules
        turmeric_atom = Circle(radius=0.5, color=GOLD, fill_opacity=1).set_z_index(2)
        turmeric_label = MathTex(r"\text{Turmeric}").scale(0.5).next_to(turmeric_atom, DOWN)
        turmeric_group = VGroup(turmeric_atom, turmeric_label).move_to(RIGHT * 2 + UP * 1)
        base_atom = Circle(radius=0.5, color=BLUE_D, fill_opacity=1).set_z_index(2)
        base_label = MathTex(r"\text{Base (Soap)}").scale(0.5).next_to(base_atom, DOWN)
        base_group = VGroup(base_atom, base_label).move_to(RIGHT * 5 + UP * 1)
        plus_sign = MathTex(r"+").move_to((turmeric_group.get_center() + base_group.get_center()) / 2)
        self.play(
            FadeIn(turmeric_group),
            FadeIn(base_group),
            Write(plus_sign),
            run_time=2
        )
        # Reaction Animation
        # Narration: "Turmeric Base to kalisinappudu Red ga marutundi."
        arrow = Arrow(start=plus_sign.get_center() + DOWN, end=plus_sign.get_center() + DOWN * 3, color=WHITE)
        result_atom = Circle(radius=0.7, color=RED, fill_opacity=1).set_z_index(2).move_to(arrow.get_end() + DOWN * 0.5)
        result_label = MathTex(r"\text{Deep Red}").scale(0.6).next_to(result_atom, DOWN)
        result_group = VGroup(result_atom, result_label)
        self.play(GrowArrow(arrow), run_time=1)
        # Transform atoms into result
        self.play(
            ReplacementTransform(turmeric_group.copy(), result_group),
            ReplacementTransform(base_group.copy(), result_group),
            run_time=2
        )
        # Equation Text
        equation = MathTex(r"\text{Indicator} + \text{Base} \rightarrow \text{Color Change}")
        equation.scale(0.6).next_to(result_group, DOWN, buff=0.5)
        self.play(Write(equation), run_time=2)
        # PART 4: Reaction Shot (Student) (22s - 26s)
        # Visualizing "Surprise" using a geometric face
        face_circle = Circle(radius=0.8, color=WHITE)
        left_eye = Dot(point=face_circle.get_center() + UL * 0.3)
        right_eye = Dot(point=face_circle.get_center() + UR * 0.3)
        mouth_neutral = Line(start=face_circle.get_center() + DL * 0.3, end=face_circle.get_center() + DR * 0.3)
        student_face = VGroup(face_circle, left_eye, right_eye, mouth_neutral)
        student_face.to_edge(DR).shift(UP * 2 + LEFT * 0.5)
        self.play(FadeIn(student_face), run_time=1)
        # Animate Surprise (Mouth opens, Eyes grow)
        mouth_surprised = Circle(radius=0.15, color=WHITE).move_to(mouth_neutral)
        self.play(
            Transform(mouth_neutral, mouth_surprised),
            left_eye.animate.scale(2),
            right_eye.animate.scale(2),
            run_time=0.5
        )
        # Add "!" marks
        exclamation = MathTex(r"!").scale(2).set_color(YELLOW).next_to(student_face, UP)
        self.play(Write(exclamation), run_time=0.5)
        self.wait(2)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 26.372
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
