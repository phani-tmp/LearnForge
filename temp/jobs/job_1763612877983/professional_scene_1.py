
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):


        # Educational content
        title = Text("Linear Projection: Q, K, V", font_size=36, color=WHITE)
        title.to_edge(UP)
        self.play(Write(title), run_time=1)
        input_sq1 = Square(side_length=0.6, color=WHITE, fill_opacity=0.5)
        input_sq2 = Square(side_length=0.6, color=WHITE, fill_opacity=0.5)
        input_sq3 = Square(side_length=0.6, color=WHITE, fill_opacity=0.5)
        input_vec = VGroup(input_sq1, input_sq2, input_sq3).arrange(DOWN, buff=0)
        input_vec.to_edge(LEFT, buff=2)
        input_label = Text("Input Embedding", font_size=20).next_to(input_vec, DOWN)
        self.play(Create(input_vec), Write(input_label), run_time=1.5)
        wq = Square(side_length=1.0, color=BLUE, fill_opacity=0.5)
        wk = Square(side_length=1.0, color=YELLOW, fill_opacity=0.5)
        wv = Square(side_length=1.0, color=RED, fill_opacity=0.5)
        weights = VGroup(wq, wk, wv).arrange(DOWN, buff=1.0).shift(RIGHT * 0.5)
        wq_label = Text("W_Q", font_size=20).move_to(wq)
        wk_label = Text("W_K", font_size=20).move_to(wk)
        wv_label = Text("W_V", font_size=20).move_to(wv)
        self.play(FadeIn(weights), Write(wq_label), Write(wk_label), Write(wv_label), run_time=1.5)
        l1 = Line(input_vec.get_right(), wq.get_left(), color=BLUE)
        l2 = Line(input_vec.get_right(), wk.get_left(), color=YELLOW)
        l3 = Line(input_vec.get_right(), wv.get_left(), color=RED)
        self.play(Create(l1), Create(l2), Create(l3), run_time=1.5)
        q_arrow = Arrow(start=LEFT, end=RIGHT, color=BLUE).next_to(wq, RIGHT, buff=1)
        k_arrow = Arrow(start=LEFT, end=RIGHT, color=YELLOW).next_to(wk, RIGHT, buff=1)
        v_arrow = Arrow(start=LEFT, end=RIGHT, color=RED).next_to(wv, RIGHT, buff=1)
        q_text = Text("Query", font_size=20, color=BLUE).next_to(q_arrow, UP, buff=0.1)
        k_text = Text("Key", font_size=20, color=YELLOW).next_to(k_arrow, UP, buff=0.1)
        v_text = Text("Value", font_size=20, color=RED).next_to(v_arrow, UP, buff=0.1)
        self.play(TransformFromCopy(wq, q_arrow), TransformFromCopy(wk, k_arrow), TransformFromCopy(wv, v_arrow), run_time=2)
        self.play(Write(q_text), Write(k_text), Write(v_text), run_time=1.5)
        self.wait(2)


