
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        
        
        # Educational content
        title = Text("Scaled Dot-Product Attention", font_size=36).to_edge(UP)
        self.play(Write(title))
        q_mat = VGroup(*[Square(side_length=0.6).set_fill(BLUE, 0.5).set_stroke(WHITE, 1) for _ in range(6)]).arrange_in_grid(rows=2, cols=3, buff=0).shift(LEFT * 4.5)
        k_mat = VGroup(*[Square(side_length=0.6).set_fill(YELLOW, 0.5).set_stroke(WHITE, 1) for _ in range(6)]).arrange_in_grid(rows=3, cols=2, buff=0).next_to(q_mat, RIGHT, buff=0.5)
        q_label = Text("Queries", font_size=20).next_to(q_mat, DOWN)
        k_label = Text("Keys.T", font_size=20).next_to(k_mat, DOWN)
        self.play(FadeIn(q_mat, shift=UP), Write(q_label))
        self.play(FadeIn(k_mat, shift=UP), Write(k_label))
        scores = VGroup(*[Square(side_length=0.6).set_fill(WHITE, 0.2).set_stroke(WHITE, 1) for _ in range(4)]).arrange_in_grid(rows=2, cols=2, buff=0).next_to(k_mat, RIGHT, buff=1.5)
        score_label = Text("Scores", font_size=20).next_to(scores, UP)
        arrow1 = Arrow(k_mat.get_right(), scores.get_left(), buff=0.2, color=WHITE)
        self.play(GrowArrow(arrow1))
        self.play(TransformFromCopy(VGroup(q_mat, k_mat), scores), Write(score_label))
        softmax_text = Text("Softmax", font_size=18, color=YELLOW).next_to(scores, DOWN)
        self.play(Write(softmax_text))
        self.play(
            scores[0].animate.set_fill(opacity=0.9),
            scores[1].animate.set_fill(opacity=0.1),
            scores[2].animate.set_fill(opacity=0.2),
            scores[3].animate.set_fill(opacity=0.8)
        )
        v_mat = VGroup(*[Square(side_length=0.6).set_fill(BLUE, 0.5).set_stroke(WHITE, 1) for _ in range(6)]).arrange_in_grid(rows=2, cols=3, buff=0).next_to(scores, RIGHT, buff=0.5)
        v_label = Text("Values", font_size=20).next_to(v_mat, DOWN)
        self.play(FadeIn(v_mat, shift=LEFT), Write(v_label))
        output = VGroup(*[Square(side_length=0.6).set_fill(RED, 0.7).set_stroke(WHITE, 1) for _ in range(6)]).arrange_in_grid(rows=2, cols=3, buff=0).next_to(v_mat, RIGHT, buff=1.5)
        out_label = Text("Context", font_size=20).next_to(output, UP)
        arrow2 = Arrow(v_mat.get_right(), output.get_left(), buff=0.2, color=WHITE)
        self.play(GrowArrow(arrow2))
        self.play(TransformFromCopy(VGroup(scores, v_mat), output), Write(out_label))
        self.wait(2)
        
        
