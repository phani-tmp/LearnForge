
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Differentiate between action-r", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Setup Objects: Collision Pair (Left) and Single Object (Right)
        ball_a = Circle(radius=0.6, color=BLUE, fill_opacity=0.8).shift(LEFT * 5)
        ball_b = Circle(radius=0.6, color=YELLOW, fill_opacity=0.8).shift(LEFT * 1)
        box = Square(side_length=1.5, color=WHITE, fill_opacity=0.5).shift(RIGHT * 3.5)
        # Animation 1: The Collision
        self.play(
            ball_a.animate.move_to(LEFT * 3.6),
            ball_b.animate.move_to(LEFT * 2.4),
            run_time=1.0
        )
        # Animation 2: Action-Reaction Pairs (Red)
        # Concept: Forces act on DIFFERENT objects (A pushes B, B pushes A)
        # Arrows originate from contact point (-3.0)
        force_on_a = Arrow(start=LEFT * 3.0, end=LEFT * 4.5, color=RED, buff=0)
        force_on_b = Arrow(start=LEFT * 3.0, end=LEFT * 1.5, color=RED, buff=0)
        text_ar = Text("Action-Reaction", font_size=24).next_to(ball_a, UP, buff=1.5).shift(RIGHT*0.6)
        sub_ar = Text("Different Objects", font_size=20, color=RED).next_to(ball_a, DOWN, buff=0.8).shift(RIGHT*0.6)
        self.play(
            Create(force_on_a),
            Create(force_on_b),
            Write(text_ar),
            run_time=1.5
        )
        self.play(FadeIn(sub_ar), run_time=1.0)
        # Animation 3: Balanced Forces (Green)
        # Concept: Opposing forces act on the SAME object (Box)
        force_push_left = Arrow(start=RIGHT * 1.5, end=RIGHT * 2.75, color=GREEN, buff=0)
        force_push_right = Arrow(start=RIGHT * 5.5, end=RIGHT * 4.25, color=GREEN, buff=0)
        text_bal = Text("Balanced Forces", font_size=24).next_to(box, UP, buff=1.5)
        sub_bal = Text("Single Object", font_size=20, color=GREEN).next_to(box, DOWN, buff=0.8)
        self.play(
            FadeIn(box),
            Create(force_push_left),
            Create(force_push_right),
            Write(text_bal),
            run_time=1.5
        )
        self.play(FadeIn(sub_bal), run_time=1.0)
        self.wait(1)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
