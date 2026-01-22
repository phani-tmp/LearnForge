
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):


        # Educational content
        title = Text("Scaled Dot-Product Attention", font_size=36).to_edge(UP)
        self.play(Write(title))
        q_box = Square(side_length=1.2, color=BLUE, fill_opacity=0.5).shift(LEFT * 4 + UP * 0.8)
        q_text = Text("Q", color=WHITE).move_to(q_box)
        k_box = Square(side_length=1.2, color=YELLOW, fill_opacity=0.5).shift(LEFT * 4 + DOWN * 0.8)
        k_text = Text("K", color=WHITE).move_to(k_box)
        self.play(Create(q_box), Write(q_text), Create(k_box), Write(k_text))
        op_arrow = Arrow(start=LEFT * 2.8, end=LEFT * 1.2, buff=0.1)
        self.play(Create(op_arrow))
        scores_box = Square(side_length=1.5, color=WHITE).move_to(ORIGIN)
        scores_text = Text("Scores", font_size=24).move_to(scores_box)
        self.play(FadeIn(scores_box), Write(scores_text))
        scale_label = MathTex(r"\frac{1}{\sqrt{d_k}}", color=YELLOW).next_to(scores_box, UP)
        self.play(Write(scale_label))
        self.play(scores_box.animate.set_fill(WHITE, opacity=0.2))
        softmax_arrow = Arrow(start=RIGHT * 1.2, end=RIGHT * 3.5, buff=0.1)
        softmax_label = Text("Softmax", font_size=20, color=BLUE).next_to(softmax_arrow, UP)
        self.play(Create(softmax_arrow), Write(softmax_label))
        weights_box = Square(side_length=1.5, color=RED, fill_opacity=0.8).move_to(RIGHT * 4.5)
        weights_text = Text("Weights", font_size=24, color=WHITE).move_to(weights_box)
        self.play(TransformFromCopy(scores_box, weights_box), Write(weights_text))
        self.wait(2)


