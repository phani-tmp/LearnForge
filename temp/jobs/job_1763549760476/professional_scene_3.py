
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        
        
        # Educational content
        title = Text("Weighted Aggregation of Values", font_size=34).to_edge(UP)
        self.play(Write(title))
        s1 = Square(side_length=0.8, color=WHITE).shift(LEFT * 3 + UP * 2)
        s2 = Square(side_length=0.8, color=WHITE).shift(UP * 2)
        s3 = Square(side_length=0.8, color=WHITE).shift(RIGHT * 3 + UP * 2)
        l1 = Text("x1", font_size=24).move_to(s1)
        l2 = Text("x2", font_size=24).move_to(s2)
        l3 = Text("x3", font_size=24).move_to(s3)
        self.play(Create(s1), Create(s2), Create(s3), Write(l1), Write(l2), Write(l3))
        v1 = Arrow(s1.get_bottom(), s1.get_bottom() + DOWN * 1.5, color=BLUE, buff=0.1)
        v2 = Arrow(s2.get_bottom(), s2.get_bottom() + DOWN * 1.5, color=BLUE, buff=0.1)
        v3 = Arrow(s3.get_bottom(), s3.get_bottom() + DOWN * 1.5, color=BLUE, buff=0.1)
        v1_lbl = Text("V1", font_size=20, color=BLUE).next_to(v1, LEFT)
        v2_lbl = Text("V2", font_size=20, color=BLUE).next_to(v2, LEFT)
        v3_lbl = Text("V3", font_size=20, color=BLUE).next_to(v3, RIGHT)
        self.play(GrowArrow(v1), GrowArrow(v2), GrowArrow(v3), FadeIn(v1_lbl), FadeIn(v2_lbl), FadeIn(v3_lbl))
        w1 = Text("0.1", font_size=24, color=YELLOW).next_to(v1, RIGHT)
        w2 = Text("0.7", font_size=24, color=YELLOW).next_to(v2, RIGHT)
        w3 = Text("0.2", font_size=24, color=YELLOW).next_to(v3, LEFT)
        self.play(Write(w1), Write(w2), Write(w3))
        v1_new = Arrow(s1.get_bottom(), s1.get_bottom() + DOWN * 0.3, color=BLUE, buff=0.1)
        v2_new = Arrow(s2.get_bottom(), s2.get_bottom() + DOWN * 1.4, color=BLUE, buff=0.1)
        v3_new = Arrow(s3.get_bottom(), s3.get_bottom() + DOWN * 0.6, color=BLUE, buff=0.1)
        self.play(Transform(v1, v1_new), Transform(v2, v2_new), Transform(v3, v3_new), w1.animate.scale(0.8), w2.animate.scale(1.2), w3.animate.scale(0.9))
        agg_circ = Circle(radius=0.6, color=RED).move_to(DOWN * 1)
        agg_text = Text("Sum", font_size=20, color=WHITE).move_to(agg_circ)
        self.play(Create(agg_circ), Write(agg_text))
        self.play(v1.animate.move_to(agg_circ.get_center()), v2.animate.move_to(agg_circ.get_center()), v3.animate.move_to(agg_circ.get_center()), FadeOut(w1), FadeOut(w2), FadeOut(w3), FadeOut(v1_lbl), FadeOut(v2_lbl), FadeOut(v3_lbl))
        self.play(FadeOut(v1), FadeOut(v2), FadeOut(v3))
        out_arrow = Arrow(agg_circ.get_bottom(), agg_circ.get_bottom() + DOWN * 1.5, color=RED, buff=0.1)
        out_lbl = Text("Context Vector", font_size=24, color=RED).next_to(out_arrow, RIGHT)
        self.play(GrowArrow(out_arrow), Write(out_lbl))
        self.wait(1)
        
        
