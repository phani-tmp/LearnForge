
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
                # Setup Narration Text
        text_intro = Text("Imagine a game of hide and seek...", font_size=32).to_edge(UP)
        text_count = Text("Close your eyes, count to ten...", font_size=32).to_edge(UP)
        text_guess = Text("Where is the marble hiding?", font_size=32).to_edge(UP)
        # --- 1. Create The Child (Geometric Style) ---
        head = Circle(radius=0.5, color=WHITE, stroke_width=4)
        body = Line(head.get_bottom(), head.get_bottom() + DOWN*1.2, color=WHITE, stroke_width=4)
        arms = VGroup(
            Line(body.get_top() + DOWN*0.2, body.get_top() + DOWN*0.5 + LEFT*0.6, color=WHITE, stroke_width=4),
            Line(body.get_top() + DOWN*0.2, body.get_top() + DOWN*0.5 + RIGHT*0.6, color=WHITE, stroke_width=4)
        )
        legs = VGroup(
            Line(body.get_bottom(), body.get_bottom() + DOWN*0.8 + LEFT*0.4, color=WHITE, stroke_width=4),
            Line(body.get_bottom(), body.get_bottom() + DOWN*0.8 + RIGHT*0.4, color=WHITE, stroke_width=4)
        )
        # Hands to cover eyes
        hands = VGroup(
            Circle(radius=0.15, color=WHITE, fill_opacity=1).move_to(head.get_center() + LEFT*0.15 + DOWN*0.1),
            Circle(radius=0.15, color=WHITE, fill_opacity=1).move_to(head.get_center() + RIGHT*0.15 + DOWN*0.1)
        )
        child_base = VGroup(head, body, arms, legs)
        child_full = VGroup(child_base, hands).move_to(LEFT*3)
        # --- 2. Create The Room (Furniture) ---
        # Sofa: Opaque to hide the marble behind it
        sofa_body = Rectangle(width=3.2, height=1.2, color=GREY, fill_opacity=1, stroke_color=WHITE)
        sofa_back = Rectangle(width=3.2, height=0.5, color=GREY, fill_opacity=1, stroke_color=WHITE).next_to(sofa_body, UP, buff=0)
        sofa = VGroup(sofa_body, sofa_back).move_to(RIGHT*2 + DOWN*1.0)
        # Table: Opaque
        table = Rectangle(width=1.5, height=0.8, color=TEAL, fill_opacity=1, stroke_color=WHITE).move_to(LEFT*1 + DOWN*1.5)
        # --- 3. Create The Marble ---
        marble_core = Dot(radius=0.1, color=BLUE)
        marble_glow = Circle(radius=0.25, color=BLUE, fill_opacity=0.3, stroke_width=0)
        marble = VGroup(marble_glow, marble_core)
        # Start position off-screen left
        marble.move_to(LEFT*7 + DOWN*1.5)
        # --- 4. Animation Sequence ---
        # Scene Start: Show Child and Intro Text (2s)
        self.play(
            Write(text_intro),
            FadeIn(child_base),
            run_time=1.5
        )
        # Child covers eyes and counts (2s)
        self.play(
            ReplacementTransform(text_intro, text_count),
            FadeIn(hands), # Hands appear over eyes
            run_time=1.0
        )
        # Counting numbers effect
        count_nums = VGroup(*[Text(str(i), font_size=24) for i in [1, 5, 10]])
        count_nums.arrange(RIGHT, buff=0.5).next_to(child_full, UP)
        self.play(Write(count_nums), run_time=1.0)
        # Transition to Room View (2s)
        # Move child to corner, fade out numbers, bring in furniture
        self.play(
            FadeOut(count_nums),
            child_full.animate.scale(0.7).to_corner(UL),
            FadeIn(table),
            FadeIn(sofa),
            run_time=1.5
        )
        # Marble Action (3s)
        # Important: Ensure proper Z-index so marble goes BEHIND furniture
        self.add(marble)
        self.bring_to_front(table)
        self.bring_to_front(sofa)
        # Define path: Enters left, passes table, ends behind sofa
        roll_path = Line(LEFT*7 + DOWN*1.5, RIGHT*2 + DOWN*1.5)
        self.play(
            ReplacementTransform(text_count, text_guess),
            MoveAlongPath(marble, roll_path, rate_func=linear),
            run_time=3.0
        )
        # The Guess (2s)
        # Question marks appear to show uncertainty
        q_marks = VGroup(
            Text("?", font_size=60, color=YELLOW).next_to(sofa, UP),
            Text("?", font_size=40, color=YELLOW).next_to(table, UP),
            Text("?", font_size=40, color=YELLOW).move_to(LEFT*3 + DOWN*1)
        )
        self.play(
            FadeIn(q_marks, shift=UP*0.5),
            run_time=1.5
        )
        self.wait(1)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 11.108
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
