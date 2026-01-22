
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Engaging intro
        title = Text("Synthesize the final context vector by a", font_size=42, color=WHITE, weight=BOLD)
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
        title = Text("Context Vector Synthesis", font_size=36, color=WHITE).to_edge(UP)
        self.play(Write(title))
        v1 = Square(side_length=1, color=BLUE).shift(LEFT*3)
        v2 = Square(side_length=1, color=BLUE)
        v3 = Square(side_length=1, color=BLUE).shift(RIGHT*3)
        v_group = VGroup(v1, v2, v3)
        v_labels = VGroup(Text("V1", font_size=24).move_to(v1), Text("V2", font_size=24).move_to(v2), Text("V3", font_size=24).move_to(v3))
        self.play(Create(v_group), Write(v_labels))
        w1 = Circle(radius=0.3, color=YELLOW, fill_opacity=0.5).next_to(v1, UP, buff=1.5)
        w2 = Circle(radius=0.5, color=YELLOW, fill_opacity=0.5).next_to(v2, UP, buff=1.5)
        w3 = Circle(radius=0.2, color=YELLOW, fill_opacity=0.5).next_to(v3, UP, buff=1.5)
        w_group = VGroup(w1, w2, w3)
        w_labels = VGroup(Text("0.3", font_size=16).move_to(w1), Text("0.6", font_size=16).move_to(w2), Text("0.1", font_size=16).move_to(w3))
        self.play(FadeIn(w_group), Write(w_labels))
        arrows = VGroup(Arrow(w1.get_bottom(), v1.get_top(), buff=0.1), Arrow(w2.get_bottom(), v2.get_top(), buff=0.1), Arrow(w3.get_bottom(), v3.get_top(), buff=0.1))
        self.play(Create(arrows))
        self.play(FadeOut(arrows), FadeOut(w_labels), w_group.animate.shift(DOWN*1.5).set_opacity(0))
        wv1 = Square(side_length=0.8, color=BLUE, fill_opacity=0.3).move_to(v1)
        wv2 = Square(side_length=1.4, color=BLUE, fill_opacity=0.8).move_to(v2)
        wv3 = Square(side_length=0.6, color=BLUE, fill_opacity=0.1).move_to(v3)
        weighted_group = VGroup(wv1, wv2, wv3)
        self.play(Transform(v_group, weighted_group), FadeOut(v_labels))
        plus1 = Text("+", font_size=36).move_to((v1.get_center() + v2.get_center())/2)
        plus2 = Text("+", font_size=36).move_to((v2.get_center() + v3.get_center())/2)
        self.play(FadeIn(plus1), FadeIn(plus2))
        c_vec = Square(side_length=2, color=RED, fill_opacity=1).move_to(ORIGIN)
        c_label = Text("Context", font_size=24, color=WHITE).move_to(c_vec)
        self.play(v_group[0].animate.move_to(ORIGIN), v_group[1].animate.move_to(ORIGIN), v_group[2].animate.move_to(ORIGIN), FadeOut(plus1), FadeOut(plus2))
        self.play(Transform(v_group, c_vec), Write(c_label))
        self.wait(2)
        
        # Clean outro
        self.play(
            FadeOut(title),
            *[FadeOut(mob) for mob in self.mobjects if mob != title and mob not in background_circles]
        )
        self.wait(0.5)
