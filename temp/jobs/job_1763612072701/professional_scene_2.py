
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):


        # Educational content
        title = Text("Attention: Dot Product & Softmax", font_size=32).to_edge(UP)
        self.play(Write(title))
        q_vec = Arrow(start=LEFT*4, end=LEFT*2.5 + UP*0.5, color=BLUE, buff=0)
        q_lbl = Text("Query", font_size=20, color=BLUE).next_to(q_vec, DOWN)
        self.play(Create(q_vec), Write(q_lbl))
        k_start = LEFT*1
        k1 = Arrow(start=k_start + UP*1.5, end=k_start + UP*1.5 + RIGHT*1.5 + UP*0.5, color=YELLOW, buff=0)
        k2 = Arrow(start=k_start, end=k_start + UP*1.5, color=YELLOW, buff=0)
        k3 = Arrow(start=k_start + DOWN*1.5, end=k_start + DOWN*1.5 + LEFT*1, color=YELLOW, buff=0)
        k_group = VGroup(k1, k2, k3)
        k_lbls = VGroup(Text("K1", font_size=18).next_to(k1, LEFT), Text("K2", font_size=18).next_to(k2, LEFT), Text("K3", font_size=18).next_to(k3, LEFT))
        self.play(Create(k_group), FadeIn(k_lbls))
        q_ghost = q_vec.copy().set_opacity(0.5)
        self.play(q_ghost.animate.next_to(k1, DOWN, buff=0.1), run_time=0.5)
        s1 = Text("8.0", font_size=24).next_to(k1, RIGHT, buff=1)
        self.play(Write(s1))
        self.play(q_ghost.animate.next_to(k2, RIGHT, buff=0.1), run_time=0.5)
        s2 = Text("0.5", font_size=24).next_to(k2, RIGHT, buff=1)
        self.play(Write(s2))
        self.play(q_ghost.animate.next_to(k3, DOWN, buff=0.1), run_time=0.5)
        s3 = Text("-2.0", font_size=24).next_to(k3, RIGHT, buff=1)
        self.play(Write(s3))
        self.play(FadeOut(q_ghost))
        scores = VGroup(s1, s2, s3)
        scale_text = Text("Scale & Softmax", font_size=24, color=RED).next_to(scores, UP)
        self.play(Write(scale_text))
        bar1 = Square(color=BLUE, fill_opacity=0.8).stretch_to_fit_height(0.4).stretch_to_fit_width(3.0).next_to(k1, RIGHT, buff=1)
        bar2 = Square(color=BLUE, fill_opacity=0.8).stretch_to_fit_height(0.4).stretch_to_fit_width(0.8).next_to(k2, RIGHT, buff=1).align_to(bar1, LEFT)
        bar3 = Square(color=BLUE, fill_opacity=0.8).stretch_to_fit_height(0.4).stretch_to_fit_width(0.2).next_to(k3, RIGHT, buff=1).align_to(bar1, LEFT)
        self.play(Transform(s1, bar1), Transform(s2, bar2), Transform(s3, bar3))
        p1 = Text("85%", font_size=18).next_to(bar1, RIGHT)
        p2 = Text("12%", font_size=18).next_to(bar2, RIGHT)
        p3 = Text("3%", font_size=18).next_to(bar3, RIGHT)
        self.play(FadeIn(p1), FadeIn(p2), FadeIn(p3), FadeOut(scale_text))
        self.wait(2)


