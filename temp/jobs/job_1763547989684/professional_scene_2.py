
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Engaging intro
        title = Text("Demonstrate the calculation of relevance", font_size=42, color=WHITE, weight=BOLD)
        title.to_edge(UP)
        
        # Animated background elements
        background_circles = VGroup(*[
            Circle(radius=0.3, color=BLUE_E, fill_opacity=0.1)
            .shift(np.random.uniform(-7, 7, 3))
            for _ in range(8)
        ])
        
        self.add(background_circles)
        self.play(
            LaggedStart(*[FadeIn(circle) for circle in background_circles], lag_ratio=0.2),
            Write(title, run_time=2)
        )
        self.wait(0.5)
        
        # Educational content
        title = Text("Attention Mechanism: Relevance Scores", font_size=32, color=WHITE).to_edge(UP)
        self.play(Write(title))
        q_lbl = Text("Query (Q)", font_size=24, color=BLUE).move_to(LEFT * 3 + UP * 2)
        k_lbl = Text("Keys (K)", font_size=24, color=YELLOW).move_to(RIGHT * 3 + UP * 2)
        q_vec = Text("[1.2, 0.5]", font_size=24, color=BLUE).next_to(q_lbl, DOWN)
        k_vec = Text("[[1.0, 0.1], [0.9, 0.8], ...]", font_size=24, color=YELLOW).next_to(k_lbl, DOWN)
        self.play(FadeIn(q_lbl), FadeIn(k_lbl))
        self.play(Write(q_vec), Write(k_vec))
        dot_arrow = Arrow(start=UP * 1, end=ORIGIN, color=WHITE)
        dot_lbl = Text("Dot Product", font_size=20).next_to(dot_arrow, RIGHT)
        self.play(Create(dot_arrow), FadeIn(dot_lbl))
        raw_scores = Text("[8.0, 4.0, 2.0]", font_size=32, color=WHITE).move_to(DOWN * 0.5)
        self.play(Write(raw_scores))
        scale_lbl = Text("/ sqrt(d)", font_size=24, color=RED).next_to(raw_scores, RIGHT)
        self.play(FadeIn(scale_lbl))
        scaled_scores = Text("[2.0, 1.0, 0.5]", font_size=32, color=WHITE).move_to(raw_scores.get_center())
        self.play(Transform(raw_scores, scaled_scores), FadeOut(scale_lbl))
        soft_arrow = Arrow(start=DOWN * 1, end=DOWN * 2, color=WHITE)
        soft_lbl = Text("Softmax", font_size=20).next_to(soft_arrow, RIGHT)
        self.play(Create(soft_arrow), FadeIn(soft_lbl))
        axis_h = Line(start=LEFT, end=RIGHT, color=WHITE).move_to(DOWN * 2.5 + LEFT * 2).scale(0.5)
        axis_v = Line(start=DOWN, end=UP, color=WHITE).move_to(DOWN * 2.5 + LEFT * 2.5).scale(0.5)
        curve = Arc(start_angle=0, angle=PI/2, radius=1, color=RED).move_to(DOWN * 2.5 + LEFT * 2)
        self.play(Create(axis_h), Create(axis_v), Create(curve))
        final_probs = Text("[0.65, 0.25, 0.10]", font_size=32, color=BLUE).move_to(DOWN * 3)
        self.play(Write(final_probs))
        self.wait(2)
        
        # Clean outro
        self.play(
            FadeOut(title),
            *[FadeOut(mob) for mob in self.mobjects if mob != title and mob not in background_circles]
        )
        self.wait(0.5)
