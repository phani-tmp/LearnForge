
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):


        # Educational content
        title = Text("Weighted Aggregation", font_size=40)
        self.play(Write(title))
        self.play(title.animate.to_edge(UP))
        v1 = Square(side_length=1, color=BLUE, fill_opacity=0.5).shift(LEFT*4 + UP*2)
        v2 = Square(side_length=1, color=BLUE, fill_opacity=0.5).shift(LEFT*4)
        v3 = Square(side_length=1, color=BLUE, fill_opacity=0.5).shift(LEFT*4 + DOWN*2)
        v_label = Text("Values", font_size=24).next_to(v1, UP, buff=0.5)
        self.play(Create(v1), Create(v2), Create(v3), Write(v_label))
        p1 = Text("0.1", color=YELLOW, font_size=30).next_to(v1, LEFT)
        p2 = Text("0.7", color=YELLOW, font_size=30).next_to(v2, LEFT)
        p3 = Text("0.2", color=YELLOW, font_size=30).next_to(v3, LEFT)
        self.play(FadeIn(p1), FadeIn(p2), FadeIn(p3))
        self.play(v1.animate.scale(0.3).set_fill(opacity=0.2), v2.animate.scale(1.2).set_fill(opacity=1.0), v3.animate.scale(0.5).set_fill(opacity=0.4), run_time=2)
        output = Square(side_length=1.5, color=RED, fill_opacity=1).shift(RIGHT*3)
        arrow1 = Arrow(start=v1.get_right(), end=output.get_left(), color=WHITE)
        arrow2 = Arrow(start=v2.get_right(), end=output.get_left(), color=WHITE)
        arrow3 = Arrow(start=v3.get_right(), end=output.get_left(), color=WHITE)
        self.play(Create(arrow1), Create(arrow2), Create(arrow3))
        out_label = Text("Context Vector", color=RED, font_size=24).next_to(output, UP)
        self.play(v1.animate.move_to(output.get_center()), v2.animate.move_to(output.get_center()), v3.animate.move_to(output.get_center()), run_time=1.5)
        self.play(ReplacementTransform(VGroup(v1, v2, v3), output), FadeOut(arrow1), FadeOut(arrow2), FadeOut(arrow3), FadeOut(p1), FadeOut(p2), FadeOut(p3), Write(out_label))
        self.wait(2)


