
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
                # Scene 2: The Game of Guessing Where the Particle Is - Part 1
        # 1. Setup the Child (Stick figure style for geometric simplicity)
        # Head
        head = Circle(radius=0.5, color=WHITE, stroke_width=4)
        # Body
        body = Line(head.get_bottom(), head.get_bottom() + DOWN * 1.5, color=WHITE, stroke_width=4)
        # Arms (initially down)
        left_arm = Line(body.get_center() + UP * 0.2, body.get_center() + DL * 0.8, color=WHITE)
        right_arm = Line(body.get_center() + UP * 0.2, body.get_center() + DR * 0.8, color=WHITE)
        # Legs
        left_leg = Line(body.get_end(), body.get_end() + DL * 0.8, color=WHITE)
        right_leg = Line(body.get_end(), body.get_end() + DR * 0.8, color=WHITE)
        child_group = VGroup(head, body, left_arm, right_arm, left_leg, right_leg)
        child_group.to_edge(LEFT, buff=2)
        # Hands (Circles that will cover eyes)
        l_hand = Circle(radius=0.1, color=WHITE, fill_opacity=1).move_to(left_arm.get_end())
        r_hand = Circle(radius=0.1, color=WHITE, fill_opacity=1).move_to(right_arm.get_end())
        hands = VGroup(l_hand, r_hand)
        # Eyes (Simple dots)
        eye_l = Dot(point=head.get_center() + UL * 0.15, radius=0.05)
        eye_r = Dot(point=head.get_center() + UR * 0.15, radius=0.05)
        eyes = VGroup(eye_l, eye_r)
        # 2. Setup the Magic Marble
        core = Circle(radius=0.12, color=BLUE, fill_opacity=1)
        glow = Circle(radius=0.25, color=BLUE, fill_opacity=0.3, stroke_width=0)
        marble = VGroup(glow, core)
        marble.next_to(right_leg, RIGHT, buff=0.5)
        # 3. Setup the Room/Shadows
        room_box = Rectangle(height=5, width=6, color=GREY).to_edge(RIGHT, buff=0.5)
        room_label = MathTex(r"\text{The Shadows}").next_to(room_box, UP)
        # A dark overlay to represent the 'unknown'
        shadow_overlay = Rectangle(height=5, width=6, color=BLACK, fill_opacity=0.9).move_to(room_box)
        # ANIMATION SEQUENCE (Total approx 11.44s)
        # Segment 1: Intro (0s - 2.5s)
        # Narration: "Imagine you are playing hide and seek with a tiny magic marble."
        self.play(
            Create(child_group),
            Create(hands),
            Create(eyes),
            FadeIn(marble, shift=UP),
            run_time=2.5,
            rate_func=linear
        )
        # Segment 2: Covering Eyes (2.5s - 5.5s)
        # Narration: "You close your eyes, count to ten..."
        # Animate hands moving to cover eyes
        hands_covered = VGroup(
            Circle(radius=0.1, color=WHITE, fill_opacity=1).move_to(eye_l.get_center()),
            Circle(radius=0.1, color=WHITE, fill_opacity=1).move_to(eye_r.get_center())
        )
        # Arms moving up visually
        arms_up = VGroup(
            Line(body.get_center() + UP * 0.2, eye_l.get_center(), color=WHITE),
            Line(body.get_center() + UP * 0.2, eye_r.get_center(), color=WHITE)
        )
        count_tex = MathTex(r"1... 2... 3...").next_to(head, UP)
        self.play(
            Transform(hands, hands_covered),
            Transform(VGroup(left_arm, right_arm), arms_up),
            Write(count_tex),
            run_time=3,
            rate_func=smooth
        )
        # Segment 3: The Run Away (5.5s - 8.5s)
        # Narration: "...and the marble runs away to hide."
        self.play(
            Create(room_box),
            Write(room_label),
            # Marble moves into the box
            marble.animate.move_to(room_box.get_center() + DL * 1.5),
            run_time=3,
            rate_func=linear
        )
        # Segment 4: Vanishing into Uncertainty (8.5s - 11.44s)
        # Narration: "You don't know exactly where it is right now."
        # Marble moves deeper and fades, shadow covers it
        question_mark = MathTex(r"?").scale(2).move_to(room_box.get_center())
        self.play(
            marble.animate.move_to(room_box.get_center() + UR * 1),
            FadeIn(shadow_overlay),
            FadeOut(marble), # Marble vanishes in the dark
            FadeIn(question_mark),
            run_time=2.94,
            rate_func=smooth
        )
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 11.444
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
