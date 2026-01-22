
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

class MyScene(MovingCameraScene):
    def construct(self):
        # NO HEADER - Handled by UI
        
        # Main Content
        # Scene: SLO 1: Introduction to the Problem and Function Definitions - Part 2
        # Time Estimate: ~10.5 seconds
        # 1. Setup Badge
        badge_shape = RoundedRectangle(corner_radius=0.2, height=1.0, width=3.5, color=BLUE, fill_opacity=0.2)
        badge_text = Text("Unique Solution", font_size=24, color=WHITE)
        badge_group = VGroup(badge_shape, badge_text).to_corner(UR)
        # 2. Setup Central Elements (The Problem)
        # Target Value
        target_label = Text("Target: 8", font_size=40, color=YELLOW).to_edge(UP, buff=1.5)
        # The Source Element (The number 4)
        source_box = Square(side_length=1.2, color=TEAL)
        source_num = Text("4", font_size=48)
        source_group = VGroup(source_box, source_num).shift(LEFT * 4)
        # The "Self-Pairing" Equation structure
        # We want to visualize 4 + 4 = 8
        slot_1 = Square(side_length=1.2, color=GREY, stroke_opacity=0.5).shift(LEFT * 1.5)
        slot_2 = Square(side_length=1.2, color=GREY, stroke_opacity=0.5).shift(RIGHT * 1.5)
        plus_sign = Text("+", font_size=48).move_to((slot_1.get_center() + slot_2.get_center()) / 2)
        # Copies for animation
        copy_1 = source_group.copy()
        copy_2 = source_group.copy()
        # The Forbidden Indicator
        cross_line_1 = Line(start=DL, end=UR, color=RED, stroke_width=8).scale(2)
        cross_line_2 = Line(start=UL, end=DR, color=RED, stroke_width=8).scale(2)
        cross_mark = VGroup(cross_line_1, cross_line_2).move_to(plus_sign.get_center())
        forbidden_text = Text("Cannot use same element twice", font_size=24, color=RED).next_to(cross_mark, DOWN)
        # --- ANIMATION SEQUENCE ---
        # Segment 1: The Constraint Badge (0s - 3s)
        # Narration: "There are key constraints to remember. We must assume that every input has exactly one solution..."
        self.play(
            FadeIn(badge_group, shift=DOWN),
            run_time=1.5
        )
        self.wait(1.5)
        # Segment 2: Setup the context (3s - 5s)
        # Narration: "...and importantly..."
        self.play(
            Write(target_label),
            Create(source_group),
            FadeIn(VGroup(slot_1, slot_2, plus_sign)),
            run_time=2.0
        )
        # Segment 3: The Illegal Move (5s - 8s)
        # Narration: "...we cannot use the same element twice to reach the target."
        # Visualize the 4 trying to be in two places at once
        self.play(
            Transform(copy_1, slot_1), # Visualizing the first use
            Transform(copy_2, slot_2), # Visualizing the second use (the duplicate)
            run_time=2.0
        )
        # Ensure the text "4" is visible on top of the transformed squares
        # (Since we transformed the groups, the text is inside copy_1 and copy_2)
        self.wait(1.0)
        # Segment 4: The Restriction (8s - 10.46s)
        # Slam the Red X down
        self.play(
            Create(cross_mark),
            Write(forbidden_text),
            source_group.animate.set_color(GREY), # Dim the source to show failure
            run_time=0.5
        )
        # Final hold to fill time
        self.wait(1.96)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 10.46
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
