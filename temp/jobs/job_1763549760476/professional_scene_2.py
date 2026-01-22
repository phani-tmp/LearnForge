
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        
        
        # Educational content
        title = Text("Scaled Dot-Product Attention", font_size=36, color=WHITE)
        title.to_edge(UP)
        self.play(Write(title))
        q_square = Square(side_length=1.5, color=BLUE)
        q_square.shift(LEFT * 4)
        q_label = Text("Query", font_size=24, color=BLUE).next_to(q_square, UP)
        q_val = Text("Q", font_size=48, color=BLUE).move_to(q_square.get_center())
        k_square = Square(side_length=1.5, color=YELLOW)
        k_square.shift(LEFT * 1.5)
        k_label = Text("Key", font_size=24, color=YELLOW).next_to(k_square, UP)
        k_val = Text("K", font_size=48, color=YELLOW).move_to(k_square.get_center())
        self.play(Create(q_square), Write(q_label), Write(q_val))
        self.play(Create(k_square), Write(k_label), Write(k_val))
        arrow = Arrow(start=LEFT * 0.5, end=RIGHT * 1.5, color=WHITE)
        self.play(Create(arrow))
        raw_score_box = Square(side_length=1.5, color=WHITE)
        raw_score_box.shift(RIGHT * 3)
        raw_text = Text("9.0", font_size=36).move_to(raw_score_box.get_center())
        raw_label = Text("Raw Score", font_size=24).next_to(raw_score_box, UP)
        self.play(Create(raw_score_box), Write(raw_text), FadeIn(raw_label))
        self.wait(1)
        softmax_box = Square(side_length=1.5, color=RED)
        softmax_box.set_fill(RED, opacity=0.8)
        softmax_box.move_to(raw_score_box.get_center())
        softmax_text = Text("0.95", font_size=36, color=WHITE).move_to(softmax_box.get_center())
        softmax_label = Text("Softmax", font_size=24, color=RED).next_to(softmax_box, UP)
        self.play(Transform(raw_score_box, softmax_box), Transform(raw_text, softmax_text), Transform(raw_label, softmax_label))
        self.wait(2)
        
        
