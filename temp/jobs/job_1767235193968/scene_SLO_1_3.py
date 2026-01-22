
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
                # Scene 1: Introduction to Tastes in Food and Substances (Ruchulu) - Part 3
        # 1. MANGO TRANSFORMATION (0s - 7s)
        # Narration: "Think about it. A mango is sour when raw..."
        raw_mango_body = Ellipse(width=2, height=3, color=GREEN, fill_opacity=1).rotate(PI/6)
        raw_mango_stem = Line(raw_mango_body.get_top(), raw_mango_body.get_top() + UP*0.5, color=ORANGE, stroke_width=5)
        raw_mango = VGroup(raw_mango_body, raw_mango_stem)
        raw_mango.move_to(ORIGIN)
        label_raw = MathTex(r"\text{Raw (Sour)}").next_to(raw_mango, DOWN)
        self.play(FadeIn(raw_mango), Write(label_raw), run_time=1.5)
        self.wait(1)
        # Narration: "...but turns sweet when ripe."
        ripe_mango_body = raw_mango_body.copy().set_color(GOLD)
        ripe_mango = VGroup(ripe_mango_body, raw_mango_stem.copy())
        ripe_mango.move_to(ORIGIN)
        label_ripe = MathTex(r"\text{Ripe (Sweet)}").next_to(ripe_mango, DOWN)
        self.play(
            Transform(raw_mango_body, ripe_mango_body),
            ReplacementTransform(label_raw, label_ripe),
            run_time=2.5,
            rate_func=linear
        )
        self.wait(1)
        # Transition to next part
        self.play(FadeOut(raw_mango), FadeOut(raw_mango_stem), FadeOut(label_ripe), run_time=0.5)
        # 2. LEMON AND SALT (7s - 14s)
        # Narration: "Similarly, if you add salt to lemon juice, the taste changes, right?"
        # Objects
        glass = Rectangle(width=1.5, height=2.5, color=WHITE, stroke_width=4).move_to(DOWN * 0.5)
        juice_level = Rectangle(width=1.4, height=0.1, color=YELLOW, fill_opacity=0.6, stroke_width=0)
        juice_level.move_to(glass.get_bottom() + UP * 0.05)
        lemon = Circle(radius=0.5, color=YELLOW, fill_opacity=1).move_to(glass.get_top() + UP * 1.5)
        hand_squeeze = VGroup(
            Line(lemon.get_left() + LEFT*0.5, lemon.get_left(), color=WHITE),
            Line(lemon.get_right() + RIGHT*0.5, lemon.get_right(), color=WHITE)
        )
        self.play(Create(glass), FadeIn(lemon), FadeIn(hand_squeeze), run_time=1)
        # Squeeze Animation
        squeezed_lemon = Ellipse(width=1.2, height=0.6, color=YELLOW, fill_opacity=1).move_to(lemon.get_center())
        full_juice = Rectangle(width=1.4, height=1.5, color=YELLOW, fill_opacity=0.6, stroke_width=0)
        full_juice.move_to(glass.get_bottom() + UP * (1.5/2 + 0.05))
        self.play(
            Transform(lemon, squeezed_lemon),
            Transform(juice_level, full_juice),
            # Move hand inwards to simulate squeezing
            hand_squeeze[0].animate.shift(RIGHT*0.3),
            hand_squeeze[1].animate.shift(LEFT*0.3),
            run_time=1.5,
            rate_func=smooth
        )
        # Salt Animation
        salt_particles = VGroup(*[
            Dot(radius=0.05, color=WHITE).move_to(glass.get_top() + UP * 0.5 + RIGHT * (i * 0.1 - 0.2) + UP * (j * 0.1))
            for i in range(5) for j in range(3)
        ])
        self.play(FadeIn(salt_particles), run_time=0.5)
        self.play(
            salt_particles.animate.shift(DOWN * 1.5).set_opacity(0),
            juice_level.animate.set_color(TEAL), # Color change indicates taste change
            run_time=1.5,
            rate_func=linear
        )
        self.wait(0.5)
        self.play(FadeOut(glass), FadeOut(juice_level), FadeOut(lemon), FadeOut(hand_squeeze), run_time=0.5)
        # 3. FACIAL EXPRESSIONS & CONCLUSION (14s - 20.5s)
        # Narration: "This means changes occur in substances."
        # Face Setup
        face = Circle(radius=1.5, color=WHITE, stroke_width=4)
        left_eye = Dot(color=WHITE).move_to(face.get_center() + UL * 0.5)
        right_eye = Dot(color=WHITE).move_to(face.get_center() + UR * 0.5)
        # Sour Mouth (Wavy line or downward curve)
        mouth_sour = MathTex(r"\sim").scale(2).move_to(face.get_center() + DOWN * 0.5)
        # Sweet/Tasty Mouth (Smile)
        mouth_tasty = Arc(start_angle=PI, angle=PI, radius=0.5, color=WHITE).move_to(face.get_center() + DOWN * 0.3)
        face_group = VGroup(face, left_eye, right_eye, mouth_sour)
        face_group.move_to(ORIGIN)
        # Show Sour Face
        self.play(Create(face), Create(left_eye), Create(right_eye), Write(mouth_sour), run_time=1)
        label_change = MathTex(r"\text{Change in Taste?}").next_to(face, UP)
        self.play(Write(label_change), run_time=1)
        # Transform to Tasty Face
        self.play(
            ReplacementTransform(mouth_sour, mouth_tasty),
            face.animate.set_color(YELLOW), # Happy color
            run_time=1.5,
            rate_func=smooth
        )
        # Final Question Mark
        q_mark = MathTex(r"?").scale(4).set_color(RED)
        self.play(
            ReplacementTransform(face_group, q_mark), 
            FadeOut(mouth_tasty), 
            FadeOut(label_change),
            run_time=1.5
        )
        self.wait(1.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 20.516
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
