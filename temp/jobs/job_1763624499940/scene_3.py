
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Illustrate the final weighted ", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # 1. Setup the initial Value vectors (represented as Rectangles)
        # We use three vectors: Blue (Important), Red (Irrelevant), Green (Semi-important)
        val1 = Rectangle(width=1, height=2, color=BLUE, fill_opacity=0.5).shift(LEFT * 3)
        val2 = Rectangle(width=1, height=2, color=RED, fill_opacity=0.5)
        val3 = Rectangle(width=1, height=2, color=GREEN, fill_opacity=0.5).shift(RIGHT * 3)
        # Labels (Using Text, not Text)
        t1 = Text("Value A", font_size=24, color=BLUE).next_to(val1, DOWN)
        t2 = Text("Value B", font_size=24, color=RED).next_to(val2, DOWN)
        t3 = Text("Value C", font_size=24, color=GREEN).next_to(val3, DOWN)
        # Group for easier manipulation
        vectors = VGroup(val1, val2, val3)
        labels = VGroup(t1, t2, t3)
        # 2. Animation: Introduce vectors
        title = Text("Weighted Summation", font_size=36, color=WHITE).to_edge(UP)
        self.play(Write(title), Create(vectors), FadeIn(labels), run_time=1.5)
        # 3. Animation: Apply Weights (Scaling)
        # Blue gets high weight (bigger/solid), Red gets low weight (tiny/faded)
        weight_txt = Text("Apply Attention Weights", font_size=28, color=YELLOW).next_to(title, DOWN)
        self.play(
            FadeIn(weight_txt),
            # High weight
            val1.animate.scale(1.2).set_fill(opacity=1.0), 
            # Low weight
            val2.animate.scale(0.2).set_fill(opacity=0.2), 
            # Medium weight
            val3.animate.scale(0.6).set_fill(opacity=0.6),
            run_time=2.0
        )
        # 4. Animation: Summation (Merging)
        # Move all vectors to the center to combine them
        plus_lines = VGroup(
            Line(LEFT, RIGHT, color=WHITE).rotate(90 * DEGREES).move_to(LEFT*1.5),
            Line(LEFT, RIGHT, color=WHITE).rotate(90 * DEGREES).move_to(RIGHT*1.5)
        )
        self.play(
            val1.animate.move_to(ORIGIN),
            val3.animate.move_to(ORIGIN),
            # Red is already at origin
            FadeOut(labels),
            FadeOut(plus_lines),
            run_time=1.5
        )
        # 5. Final Result: Transform into the Context Vector
        # The result is a mix, represented by Yellow
        final_box = Rectangle(width=1.2, height=2.5, color=YELLOW, fill_opacity=1).move_to(ORIGIN)
        final_label = Text("Context Vector", font_size=30, color=YELLOW).next_to(final_box, DOWN)
        self.play(
            Transform(vectors, final_box),
            Transform(weight_txt, final_label),
            run_time=1.5
        )
        self.wait(0.5)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
