
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Engaging intro
        #title = Text("Visualize the linear projection mechanis", font_size=42, color=WHITE, weight=BOLD)
        #title.to_edge(UP)
        
        # Animated background elements
        #background_circles = VGroup(*[
            Circle(radius=0.3, color=BLUE_E, fill_opacity=0.1)
            .shift(np.random.uniform(-7, 7, 3))
            for _ in range(8)
        ])
        
        #self.add(background_circles)
        #self.play(
            LaggedStart(*[FadeIn(circle) for circle in background_circles], lag_ratio=0.2),
            Write(title, run_time=2)
        )
        #self.wait(0.5)
        
        # Educational content
        title = Text("Linear Projections: Embeddings to Q, K, V", font_size=36, color=WHITE).to_edge(UP)
        self.play(Write(title))
        input_vec = Square(color=WHITE, fill_opacity=0.5).stretch(2, 1).stretch(0.5, 0).shift(LEFT * 5)
        input_label = Text("Input", font_size=20, color=BLACK).move_to(input_vec)
        self.play(Create(input_vec), Write(input_label))
        wq = Square(side_length=1.5, color=RED, fill_opacity=0.3).shift(LEFT * 1.5 + UP * 2.5)
        wk = Square(side_length=1.5, color=YELLOW, fill_opacity=0.3).shift(LEFT * 1.5)
        wv = Square(side_length=1.5, color=BLUE, fill_opacity=0.3).shift(LEFT * 1.5 + DOWN * 2.5)
        wq_txt = Text("W_Q", font_size=24, color=RED).move_to(wq)
        wk_txt = Text("W_K", font_size=24, color=YELLOW).move_to(wk)
        wv_txt = Text("W_V", font_size=24, color=BLUE).move_to(wv)
        self.play(FadeIn(wq), FadeIn(wk), FadeIn(wv))
        self.play(Write(wq_txt), Write(wk_txt), Write(wv_txt))
        arrow_q = Arrow(input_vec.get_right(), wq.get_left(), color=RED, buff=0.1)
        arrow_k = Arrow(input_vec.get_right(), wk.get_left(), color=YELLOW, buff=0.1)
        arrow_v = Arrow(input_vec.get_right(), wv.get_left(), color=BLUE, buff=0.1)
        self.play(GrowArrow(arrow_q), GrowArrow(arrow_k), GrowArrow(arrow_v))
        q_vec = Square(color=RED, fill_opacity=0.8).stretch(2, 1).stretch(0.5, 0).shift(RIGHT * 3 + UP * 2.5)
        k_vec = Square(color=YELLOW, fill_opacity=0.8).stretch(2, 1).stretch(0.5, 0).shift(RIGHT * 3)
        v_vec = Square(color=BLUE, fill_opacity=0.8).stretch(2, 1).stretch(0.5, 0).shift(RIGHT * 3 + DOWN * 2.5)
        arrow_out_q = Arrow(wq.get_right(), q_vec.get_left(), color=RED, buff=0.1)
        arrow_out_k = Arrow(wk.get_right(), k_vec.get_left(), color=YELLOW, buff=0.1)
        arrow_out_v = Arrow(wv.get_right(), v_vec.get_left(), color=BLUE, buff=0.1)
        self.play(GrowArrow(arrow_out_q), GrowArrow(arrow_out_k), GrowArrow(arrow_out_v))
        self.play(
            TransformFromCopy(input_vec, q_vec),
            TransformFromCopy(input_vec, k_vec),
            TransformFromCopy(input_vec, v_vec),
            run_time=2
        )
        q_lbl = Text("Query", font_size=20, color=WHITE).next_to(q_vec, RIGHT)
        k_lbl = Text("Key", font_size=20, color=WHITE).next_to(k_vec, RIGHT)
        v_lbl = Text("Value", font_size=20, color=WHITE).next_to(v_vec, RIGHT)
        self.play(Write(q_lbl), Write(k_lbl), Write(v_lbl))
        self.wait(2)
        
        # Clean outro
        self.play(
            FadeOut(title),
            *[FadeOut(mob) for mob in self.mobjects if mob != title and mob not in background_circles]
        )
        self.wait(0.5)
