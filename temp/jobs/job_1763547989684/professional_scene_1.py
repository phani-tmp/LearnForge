
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Engaging intro
        title = Text("Visualize the linear projection of input", font_size=42, color=WHITE, weight=BOLD)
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
        title = Text("Linear Projection: Q, K, V", font_size=36)
        title.to_edge(UP)
        self.play(Write(title))
        input_x = Square(color=WHITE, fill_opacity=0.5).stretch_to_fit_width(0.5).stretch_to_fit_height(2.5)
        input_x.to_edge(LEFT, buff=1.5)
        input_label = Text("Input (x)", font_size=24).next_to(input_x, UP)
        self.play(FadeIn(input_x), Write(input_label))
        wq = Square(color=RED, fill_opacity=0.3, side_length=1.5).shift(UP * 2)
        wk = Square(color=YELLOW, fill_opacity=0.3, side_length=1.5)
        wv = Square(color=BLUE, fill_opacity=0.3, side_length=1.5).shift(DOWN * 2)
        wq_lbl = Text("W_Q", font_size=24).move_to(wq)
        wk_lbl = Text("W_K", font_size=24).move_to(wk)
        wv_lbl = Text("W_V", font_size=24).move_to(wv)
        self.play(Create(wq), Create(wk), Create(wv))
        self.play(Write(wq_lbl), Write(wk_lbl), Write(wv_lbl))
        arr_q = Arrow(input_x.get_right(), wq.get_left(), color=RED, buff=0.1)
        arr_k = Arrow(input_x.get_right(), wk.get_left(), color=YELLOW, buff=0.1)
        arr_v = Arrow(input_x.get_right(), wv.get_left(), color=BLUE, buff=0.1)
        self.play(GrowArrow(arr_q), GrowArrow(arr_k), GrowArrow(arr_v))
        q_vec = Square(color=RED, fill_opacity=0.8).stretch_to_fit_width(0.4).stretch_to_fit_height(1.5).next_to(wq, RIGHT, buff=2.5)
        k_vec = Square(color=YELLOW, fill_opacity=0.8).stretch_to_fit_width(0.4).stretch_to_fit_height(1.5).next_to(wk, RIGHT, buff=2.5)
        v_vec = Square(color=BLUE, fill_opacity=0.8).stretch_to_fit_width(0.4).stretch_to_fit_height(1.5).next_to(wv, RIGHT, buff=2.5)
        q_lbl = Text("Query", font_size=20, color=RED).next_to(q_vec, UP)
        k_lbl = Text("Key", font_size=20, color=YELLOW).next_to(k_vec, UP)
        v_lbl = Text("Value", font_size=20, color=BLUE).next_to(v_vec, UP)
        ghost_q = input_x.copy().set_color(RED)
        ghost_k = input_x.copy().set_color(YELLOW)
        ghost_v = input_x.copy().set_color(BLUE)
        self.play(ghost_q.animate.move_to(wq), ghost_k.animate.move_to(wk), ghost_v.animate.move_to(wv), run_time=1.5)
        arr_out_q = Arrow(wq.get_right(), q_vec.get_left(), color=RED, buff=0.1)
        arr_out_k = Arrow(wk.get_right(), k_vec.get_left(), color=YELLOW, buff=0.1)
        arr_out_v = Arrow(wv.get_right(), v_vec.get_left(), color=BLUE, buff=0.1)
        self.play(GrowArrow(arr_out_q), GrowArrow(arr_out_k), GrowArrow(arr_out_v))
        self.play(Transform(ghost_q, q_vec), Transform(ghost_k, k_vec), Transform(ghost_v, v_vec), Write(q_lbl), Write(k_lbl), Write(v_lbl))
        self.wait(2)
        
        # Clean outro
        self.play(
            FadeOut(title),
            *[FadeOut(mob) for mob in self.mobjects if mob != title and mob not in background_circles]
        )
        self.wait(0.5)
