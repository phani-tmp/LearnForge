
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Identify equal and opposite fo", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Create Astronaut A (Blue) - Represented by geometry
        head_a = Circle(radius=0.3, color=BLUE, fill_opacity=1).shift(UP*0.4)
        body_a = Square(side_length=0.8, color=BLUE, fill_opacity=1).shift(DOWN*0.3)
        astro_a = VGroup(head_a, body_a).move_to(LEFT * 0.5)
        # Create Astronaut B (Green) - Represented by geometry
        head_b = Circle(radius=0.3, color=GREEN, fill_opacity=1).shift(UP*0.4)
        body_b = Square(side_length=0.8, color=GREEN, fill_opacity=1).shift(DOWN*0.3)
        astro_b = VGroup(head_b, body_b).move_to(RIGHT * 0.5)
        # Create Force Vectors (Arrows)
        # Force on A points Left (Red), Force on B points Right (Yellow)
        force_left = Arrow(start=ORIGIN, end=LEFT*2.5, color=RED, buff=0.1, stroke_width=6)
        force_right = Arrow(start=ORIGIN, end=RIGHT*2.5, color=YELLOW, buff=0.1, stroke_width=6)
        # Create Labels
        text_force_a = Text("Force on Blue", font_size=24, color=RED).next_to(force_left, UP)
        text_force_b = Text("Force on Green", font_size=24, color=YELLOW).next_to(force_right, UP)
        title = Text("Newton's Third Law", font_size=36, color=WHITE).to_edge(UP)
        conclusion = Text("Equal and Opposite Forces", font_size=40, color=WHITE).to_edge(DOWN)
        # Animation Sequence (Total ~7 seconds)
        # 1. Setup the scene (1s)
        self.play(
            FadeIn(astro_a),
            FadeIn(astro_b),
            Write(title),
            run_time=1
        )
        # 2. Visualize the Forces appearing at contact (2s)
        self.play(
            GrowArrow(force_left),
            GrowArrow(force_right),
            Write(text_force_a),
            Write(text_force_b),
            run_time=2
        )
        # 3. The Push - Astronauts accelerate away, forces fade (2s)
        self.play(
            astro_a.animate.shift(LEFT * 3.5),
            astro_b.animate.shift(RIGHT * 3.5),
            FadeOut(force_left),
            FadeOut(force_right),
            FadeOut(text_force_a),
            FadeOut(text_force_b),
            run_time=2
        )
        # 4. Conclusion text (2s)
        self.play(
            Write(conclusion),
            run_time=2
        )
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
