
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
                # Setup Split Screen Backgrounds
        # Left side: Yellow tint for Acid/Lemon
        left_bg = Rectangle(height=8, width=7.2)
        left_bg.move_to(LEFT * 3.6)
        left_bg.set_fill(color=YELLOW_E, opacity=0.3)
        left_bg.set_stroke(width=0)
        # Right side: Teal tint for Base/Soap
        right_bg = Rectangle(height=8, width=7.2)
        right_bg.move_to(RIGHT * 3.6)
        right_bg.set_fill(color=TEAL_E, opacity=0.3)
        right_bg.set_stroke(width=0)
        divider = Line(UP * 4, DOWN * 4)
        divider.set_stroke(WHITE, 4)
        # --- LEFT SIDE: LEMON (ACID) ---
        # Lemon Geometry
        lemon_body = Ellipse(width=3.5, height=2.5, color=YELLOW, fill_opacity=1)
        lemon_body.move_to(LEFT * 3.5 + DOWN * 0.5)
        lemon_stem = Line(lemon_body.get_left(), lemon_body.get_left() + LEFT * 0.4 + UP * 0.2, color=GREEN, stroke_width=8)
        lemon_leaf = Ellipse(width=0.8, height=0.4, color=GREEN, fill_opacity=1)
        lemon_leaf.move_to(lemon_stem.get_end() + RIGHT * 0.2 + UP * 0.2)
        lemon_group = VGroup(lemon_body, lemon_stem, lemon_leaf)
        # Face: Neutral Expression
        eye_l = Circle(radius=0.15, color=BLACK, fill_opacity=1).move_to(lemon_body.get_center() + UL * 0.5 + RIGHT * 0.2)
        eye_r = Circle(radius=0.15, color=BLACK, fill_opacity=1).move_to(lemon_body.get_center() + UR * 0.5 + LEFT * 0.2)
        mouth_neutral = Arc(radius=0.6, start_angle=PI, angle=-PI, color=BLACK, stroke_width=4)
        mouth_neutral.move_to(lemon_body.get_center() + DOWN * 0.4)
        face_neutral = VGroup(eye_l, eye_r, mouth_neutral)
        # Face: Sour Expression (Squint eyes, puckered mouth)
        eye_l_sour = VGroup(
            Line(DL, UR).scale(0.15), Line(UL, DR).scale(0.15)
        ).set_color(BLACK).move_to(eye_l.get_center())
        eye_r_sour = VGroup(
            Line(DL, UR).scale(0.15), Line(UL, DR).scale(0.15)
        ).set_color(BLACK).move_to(eye_r.get_center())
        mouth_sour = Circle(radius=0.15, color=BLACK, stroke_width=4).move_to(mouth_neutral.get_center() + UP * 0.3)
        face_sour = VGroup(eye_l_sour, eye_r_sour, mouth_sour)
        # Text: Acid
        text_acid = MathTex(r"\text{Sour} = \text{Acid}", color=YELLOW)
        text_acid.scale(1.5).move_to(LEFT * 3.5 + UP * 2.5)
        text_acid.set_stroke(BLACK, 1, opacity=0.5) # Add outline for visibility
        # --- RIGHT SIDE: SOAP (BASE) ---
        # Soap Geometry
        soap_bar = RoundedRectangle(corner_radius=0.4, width=3.0, height=1.8, color=BLUE_D, fill_opacity=0.9)
        soap_bar.move_to(RIGHT * 3.5 + DOWN * 0.5)
        soap_text = MathTex(r"\text{Soap}", color=WHITE).scale(0.8).move_to(soap_bar)
        soap_group = VGroup(soap_bar, soap_text)
        # Bubbles
        bubbles = VGroup()
        # Create a few bubbles manually to ensure VGroup structure
        b1 = Circle(radius=0.15, color=WHITE, stroke_width=2).move_to(soap_bar.get_top() + RIGHT * 0.5)
        b2 = Circle(radius=0.10, color=WHITE, stroke_width=2).move_to(soap_bar.get_top() + LEFT * 0.2)
        b3 = Circle(radius=0.20, color=WHITE, stroke_width=2).move_to(soap_bar.get_top() + RIGHT * 0.8)
        b4 = Circle(radius=0.12, color=WHITE, stroke_width=2).move_to(soap_bar.get_top() + LEFT * 0.8)
        bubbles.add(b1, b2, b3, b4)
        # Text: Base
        text_base = MathTex(r"\text{Slippery} = \text{Base}", color=TEAL)
        text_base.scale(1.5).move_to(RIGHT * 3.5 + UP * 2.5)
        text_base.set_stroke(BLACK, 1, opacity=0.5)
        # --- ANIMATION SEQUENCE (Total ~15.5s) ---
        # 1. Intro Split Screen (1s)
        self.play(
            FadeIn(left_bg),
            FadeIn(right_bg),
            Create(divider),
            run_time=1,
            rate_func=smooth
        )
        # 2. Lemon Appearance & Narration Sync (5s)
        # "Did you know lemon..."
        self.play(
            DrawBorderThenFill(lemon_group),
            FadeIn(face_neutral),
            run_time=1.5
        )
        self.wait(0.5)
        # "Lemon is sour..." -> Face reaction
        self.play(
            Transform(face_neutral, face_sour),
            Wiggle(lemon_group, scale_value=1.1, rotation_angle=0.05 * TAU),
            run_time=1.5
        )
        # "Means it has Acid" -> Text pops up
        self.play(
            Write(text_acid),
            run_time=1.5
        )
        # 3. Soap Appearance & Narration Sync (6s)
        # "Soap is slippery..."
        self.play(
            FadeIn(soap_group, shift=UP),
            run_time=1.5
        )
        # Slippery animation: Slide soap back and forth while creating bubbles
        self.play(
            soap_group.animate.shift(RIGHT * 0.5),
            Create(bubbles),
            rate_func=linear,
            run_time=0.5
        )
        self.play(
            soap_group.animate.shift(LEFT * 1.0),
            bubbles.animate.shift(UP * 0.5).set_opacity(0.8),
            rate_func=linear,
            run_time=0.5
        )
        self.play(
            soap_group.animate.move_to(RIGHT * 3.5 + DOWN * 0.5), # Return to center
            bubbles.animate.shift(UP * 1.0).scale(1.2).set_opacity(0), # Bubbles float away
            rate_func=smooth,
            run_time=1.5
        )
        # "Means it is Base" -> Text pops up
        self.play(
            Write(text_base),
            run_time=1.5
        )
        # 4. Conclusion / Hold (3.5s)
        # Highlight the equation logic
        box_acid = SurroundingRectangle(text_acid, color=RED, buff=0.2)
        box_base = SurroundingRectangle(text_base, color=BLUE, buff=0.2)
        self.play(
            Create(box_acid),
            Create(box_base),
            run_time=1.5
        )
        self.wait(2.0) # Hold for narration completion
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 15.548
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
