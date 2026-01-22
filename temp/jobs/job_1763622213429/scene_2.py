
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Deconstruct the mathematics of", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # 1. Setup Query (Q) and Key (K) vectors
        # Representing vectors as labeled rectangles
        q_box = Rectangle(width=1.5, height=2, color=BLUE, fill_opacity=0.5)
        q_text = Text("Query", font_size=24, color=WHITE).move_to(q_box)
        q_group = VGroup(q_box, q_text).shift(LEFT * 3)
        k_box = Rectangle(width=1.5, height=2, color=GREEN, fill_opacity=0.5)
        k_text = Text("Key", font_size=24, color=WHITE).move_to(k_box)
        k_group = VGroup(k_box, k_text).shift(RIGHT * 3)
        # 2. Introduce vectors
        self.play(
            FadeIn(q_group, shift=RIGHT),
            FadeIn(k_group, shift=LEFT),
            run_time=1.5
        )
        # 3. Visualize the interaction (Dot Product)
        # Using lines to show they are being compared
        interaction_lines = VGroup(
            Line(q_group.get_right(), ORIGIN, color=WHITE),
            Line(k_group.get_left(), ORIGIN, color=WHITE)
        )
        dot_prod_text = Text("Dot Product", font_size=28, color=WHITE).shift(UP * 1.5)
        self.play(
            Create(interaction_lines),
            Write(dot_prod_text),
            run_time=1.5
        )
        # 4. Create the Result (Relevance Score)
        # A yellow circle representing the scalar output
        score_circle = Circle(radius=1.2, color=YELLOW, fill_opacity=0.8)
        score_val = Text("Score", font_size=32, color=RED).move_to(score_circle)
        score_group = VGroup(score_circle, score_val)
        relevance_label = Text("Relevance", font_size=40, color=RED).next_to(score_group, DOWN)
        # 5. Transform inputs into the score
        self.play(
            Transform(q_group, score_group),
            Transform(k_group, score_group),
            FadeOut(interaction_lines),
            FadeOut(dot_prod_text),
            run_time=2.0
        )
        # 6. Final label explanation
        self.play(Write(relevance_label), run_time=1.0)
        self.wait(1)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
