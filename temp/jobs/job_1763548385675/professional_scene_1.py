
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Engaging intro
        title = Text("Deconstruct input embeddings into distin", font_size=42, color=WHITE, weight=BOLD)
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
        title = Text("Attention Mechanism: Q, K, V", font_size=36)
        self.play(Write(title))
        self.play(title.animate.to_edge(UP))
        input_sq = Square(color=WHITE, side_length=1.2).shift(LEFT*4)
        input_lbl = Text("Embedding", font_size=20).move_to(input_sq)
        self.play(Create(input_sq), Write(input_lbl))
        path_q = Arrow(input_sq.get_right(), input_sq.get_right() + RIGHT*3 + UP*1.5, buff=0.1, color=WHITE)
        path_k = Arrow(input_sq.get_right(), input_sq.get_right() + RIGHT*3, buff=0.1, color=WHITE)
        path_v = Arrow(input_sq.get_right(), input_sq.get_right() + RIGHT*3 + DOWN*1.5, buff=0.1, color=WHITE)
        self.play(Create(path_q), Create(path_k), Create(path_v))
        q_vec = Arrow(path_q.get_end(), path_q.get_end() + RIGHT, color=RED, buff=0)
        k_vec = Arrow(path_k.get_end(), path_k.get_end() + RIGHT, color=YELLOW, buff=0)
        v_vec = Arrow(path_v.get_end(), path_v.get_end() + RIGHT, color=BLUE, buff=0)
        q_txt = Text("Query", color=RED, font_size=24).next_to(q_vec, UP)
        k_txt = Text("Key", color=YELLOW, font_size=24).next_to(k_vec, UP)
        v_txt = Text("Value", color=BLUE, font_size=24).next_to(v_vec, UP)
        self.play(Create(q_vec), Write(q_txt))
        self.play(Create(k_vec), Write(k_txt))
        self.play(Create(v_vec), Write(v_txt))
        score_line = Line(q_vec.get_center(), k_vec.get_center(), color=WHITE)
        score_lbl = Text("Attention Score", font_size=18).next_to(score_line, RIGHT)
        self.play(Create(score_line), FadeIn(score_lbl))
        self.wait(2)
        
        # Clean outro
        self.play(
            FadeOut(title),
            *[FadeOut(mob) for mob in self.mobjects if mob != title and mob not in background_circles]
        )
        self.wait(0.5)
