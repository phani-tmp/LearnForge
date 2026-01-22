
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
                # --- ASSET CREATION (GEOMETRIC ABSTRACTIONS) ---
        # 1. The Magician
        # Hat
        hat_brim = Line(start=LEFT, end=RIGHT, color=WHITE).set_length(1.2).move_to(UP * 2)
        hat_body = Rectangle(width=0.8, height=1.0, color=WHITE, fill_opacity=0).next_to(hat_brim, UP, buff=0)
        hat = VGroup(hat_brim, hat_body)
        # Face
        face = Circle(radius=0.4, color=WHITE, fill_opacity=0).next_to(hat_brim, DOWN, buff=0.1)
        # Body (Simple Cape/Suit representation)
        body = Triangle(color=BLUE, fill_opacity=0.5).scale(1.5).next_to(face, DOWN, buff=0)
        # Arms
        left_arm = Line(body.get_top() + LEFT*0.2, body.get_left() + LEFT*0.5)
        right_arm = Line(body.get_top() + RIGHT*0.2, body.get_right() + RIGHT*0.5)
        magician = VGroup(hat, face, body, left_arm, right_arm)
        magician.shift(LEFT * 2)
        # 2. The Lemon
        # Yellow ellipse
        lemon = Ellipse(width=0.8, height=0.6, color=YELLOW, fill_color=YELLOW, fill_opacity=1)
        lemon.move_to(right_arm.get_end() + RIGHT * 0.5 + UP * 0.2)
        # 3. The Knife
        # Handle and Blade
        handle = Rectangle(width=0.4, height=0.1, color=ORANGE, fill_opacity=1)
        blade = Triangle(color=GREY, fill_opacity=1).rotate(-90 * DEGREES).scale(0.3).next_to(handle, RIGHT, buff=0)
        knife = VGroup(handle, blade)
        # Position knife near the lemon, ready to cut
        knife.next_to(lemon, UP, buff=0.5).rotate(-20 * DEGREES)
        # 4. Surprised Students (Background)
        def create_face(pos):
            head = Circle(radius=0.3, color=TEAL)
            eye_l = Dot(point=head.get_center() + UL * 0.1, color=WHITE, radius=0.05)
            eye_r = Dot(point=head.get_center() + UR * 0.1, color=WHITE, radius=0.05)
            mouth = Circle(radius=0.05, color=WHITE).move_to(head.get_center() + DOWN * 0.15)
            return VGroup(head, eye_l, eye_r, mouth).move_to(pos)
        student_1 = create_face(DR * 2 + LEFT)
        student_2 = create_face(DR * 2 + RIGHT)
        students = VGroup(student_1, student_2)
        # 5. Text Elements
        # Note: Using Text for Telugu. If font is missing, Manim usually falls back to a default.
        # Ensure a font supporting Telugu is available or this might render squares.
        # We also use MathTex for the punctuation to satisfy requirements.
        # "Magic?"
        text_magic = Text("మ్యాజిక్", font_size=48, color=PURPLE)
        q_mark_1 = MathTex(r"?", color=PURPLE, font_size=64).next_to(text_magic, RIGHT)
        group_magic = VGroup(text_magic, q_mark_1).to_edge(UP).shift(LEFT * 2)
        # "Science?"
        text_science = Text("సైన్స్", font_size=48, color=TEAL)
        q_mark_2 = MathTex(r"?", color=TEAL, font_size=64).next_to(text_science, RIGHT)
        group_science = VGroup(text_science, q_mark_2).to_edge(UP).shift(RIGHT * 2)
        # --- ANIMATION SEQUENCE ---
        # Time: 0s - 3s: Setup
        self.play(
            FadeIn(magician),
            FadeIn(lemon),
            FadeIn(knife),
            run_time=2,
            rate_func=linear
        )
        self.wait(1)
        # Time: 3s - 5s: The Cut
        # Animate knife moving down through the lemon
        cut_target = knife.copy().move_to(lemon.get_center() + DOWN * 0.2).rotate(-10 * DEGREES)
        self.play(
            Transform(knife, cut_target),
            run_time=1.5,
            rate_func=smooth
        )
        # Time: 5s - 9s: The "Blood" and Reaction
        # Create droplets
        droplets = VGroup()
        for i in range(5):
            drop = Circle(radius=0.05, color=RED, fill_opacity=1)
            drop.move_to(lemon.get_bottom())
            droplets.add(drop)
        # Animate droplets falling
        self.play(
            AnimationGroup(
                *[
                    d.animate(rate_func=linear).shift(DOWN * 2).set_opacity(0)
                    for d in droplets
                ],
                lag_ratio=0.3
            ),
            FadeIn(students, shift=UP),
            run_time=4
        )
        # Time: 9s - 12s: The Question
        self.play(
            Write(group_magic),
            run_time=1.5
        )
        self.play(
            Write(group_science),
            run_time=1.5
        )
        # Time: 12s - 15.14s: Pondering/Conclusion
        # Highlight the Science part slightly
        box = SurroundingRectangle(group_science, color=YELLOW, buff=0.2)
        self.play(
            Create(box),
            run_time=1.5,
            rate_func=smooth
        )
        self.wait(1.64) # Fill remaining time to ~15.14s
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 15.14
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
