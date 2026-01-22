
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Engaging intro
        title = Text("Compute attention weights dynamically by", font_size=42, color=WHITE, weight=BOLD)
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
        title = Text("Attention: Scaled Dot-Product", font_size=36, color=WHITE).to_edge(UP)
        self.play(Write(title), run_time=1)
        q_label = Text("Query (Q)", color=BLUE, font_size=24).shift(LEFT * 3 + UP * 1.5)
        q_grid = VGroup(*[Square(side_length=0.6, color=BLUE).set_fill(BLUE, opacity=0.5) for _ in range(4)]).arrange_in_grid(2, 2).next_to(q_label, DOWN)
        self.play(FadeIn(q_label), Create(q_grid), run_time=1.5)
        k_label = Text("Key (K)", color=YELLOW, font_size=24).shift(RIGHT * 3 + UP * 1.5)
        k_grid = VGroup(*[Square(side_length=0.6, color=YELLOW).set_fill(YELLOW, opacity=0.5) for _ in range(4)]).arrange_in_grid(2, 2).next_to(k_label, DOWN)
        self.play(FadeIn(k_label), Create(k_grid), run_time=1.5)
        q_copy = q_grid.copy()
        k_copy = k_grid.copy()
        self.play(q_copy.animate.move_to(LEFT * 1), k_copy.animate.move_to(RIGHT * 1), run_time=1)
        dot_text = Text("Dot Product", font_size=20).next_to(q_copy, UP, buff=1)
        self.play(Write(dot_text), Rotate(k_copy, angle=1.5708), run_time=1)
        scores_grid = VGroup(*[Square(side_length=0.6, color=WHITE).set_fill(WHITE, opacity=0.5) for _ in range(4)]).arrange_in_grid(2, 2).move_to(DOWN * 0.5)
        scores_label = Text("Scores", font_size=24, color=WHITE).next_to(scores_grid, LEFT)
        group_to_merge = VGroup(q_copy, k_copy)
        self.play(ReplacementTransform(group_to_merge, scores_grid), FadeIn(scores_label), FadeOut(dot_text), run_time=1.5)
        scale_factor = Text("/ sqrt(d)", font_size=24, color=WHITE).next_to(scores_grid, RIGHT)
        self.play(Write(scale_factor), run_time=0.5)
        self.play(scores_grid.animate.scale(0.9), FadeOut(scale_factor), run_time=0.5)
        softmax_arrow = Arrow(start=scores_grid.get_top(), end=scores_grid.get_top() + UP, color=RED)
        softmax_text = Text("Softmax", font_size=24, color=RED).next_to(softmax_arrow, UP)
        weights_grid = VGroup(*[Square(side_length=0.6, color=RED).set_fill(RED, opacity=0.8) for _ in range(4)]).arrange_in_grid(2, 2).move_to(scores_grid.get_center())
        weights_label = Text("Attention Weights", font_size=24, color=RED).next_to(weights_grid, DOWN)
        self.play(GrowArrow(softmax_arrow), FadeIn(softmax_text), run_time=1)
        self.play(Transform(scores_grid, weights_grid), Write(weights_label), FadeOut(softmax_arrow), FadeOut(softmax_text), run_time=2)
        self.wait(1)
        
        # Clean outro
        self.play(
            FadeOut(title),
            *[FadeOut(mob) for mob in self.mobjects if mob != title and mob not in background_circles]
        )
        self.wait(0.5)
