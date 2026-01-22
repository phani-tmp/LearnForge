
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):


        # Educational content
        title = Text("Linear Projection: Input to Q, K, V", font_size=36).to_edge(UP)
        self.play(Write(title))
        input_vec = Square(side_length=1.2, color=WHITE).shift(LEFT * 4)
        input_label = Text("Input x", font_size=24).next_to(input_vec, UP)
        self.play(Create(input_vec), Write(input_label))
        wq_box = Square(side_length=1.0, color=BLUE, fill_opacity=0.2).shift(UP * 2)
        wk_box = Square(side_length=1.0, color=YELLOW, fill_opacity=0.2)
        wv_box = Square(side_length=1.0, color=RED, fill_opacity=0.2).shift(DOWN * 2)
        wq_text = Text("Wq", font_size=24).move_to(wq_box)
        wk_text = Text("Wk", font_size=24).move_to(wk_box)
        wv_text = Text("Wv", font_size=24).move_to(wv_box)
        self.play(FadeIn(wq_box), FadeIn(wk_box), FadeIn(wv_box))
        self.play(Write(wq_text), Write(wk_text), Write(wv_text))
        arrow_q = Arrow(start=input_vec.get_right(), end=wq_box.get_left(), color=BLUE, buff=0.1)
        arrow_k = Arrow(start=input_vec.get_right(), end=wk_box.get_left(), color=YELLOW, buff=0.1)
        arrow_v = Arrow(start=input_vec.get_right(), end=wv_box.get_left(), color=RED, buff=0.1)
        self.play(Create(arrow_q), Create(arrow_k), Create(arrow_v))
        q_vec = Square(side_length=0.8, color=BLUE, fill_opacity=0.8).shift(RIGHT * 4 + UP * 2)
        k_vec = Square(side_length=0.8, color=YELLOW, fill_opacity=0.8).shift(RIGHT * 4)
        v_vec = Square(side_length=0.8, color=RED, fill_opacity=0.8).shift(RIGHT * 4 + DOWN * 2)
        arrow_out_q = Arrow(start=wq_box.get_right(), end=q_vec.get_left(), color=BLUE, buff=0.1)
        arrow_out_k = Arrow(start=wk_box.get_right(), end=k_vec.get_left(), color=YELLOW, buff=0.1)
        arrow_out_v = Arrow(start=wv_box.get_right(), end=v_vec.get_left(), color=RED, buff=0.1)
        self.play(Create(arrow_out_q), Create(arrow_out_k), Create(arrow_out_v))
        temp_q = input_vec.copy().set_color(BLUE)
        temp_k = input_vec.copy().set_color(YELLOW)
        temp_v = input_vec.copy().set_color(RED)
        self.add(temp_q, temp_k, temp_v)
        self.play(
            Transform(temp_q, q_vec),
            Transform(temp_k, k_vec),
            Transform(temp_v, v_vec)
        )
        q_label = Text("Query", font_size=20).next_to(q_vec, UP)
        k_label = Text("Key", font_size=20).next_to(k_vec, UP)
        v_label = Text("Value", font_size=20).next_to(v_vec, UP)
        self.play(Write(q_label), Write(k_label), Write(v_label))
        self.wait(2)


