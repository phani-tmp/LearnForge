
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        
        
        # Educational content
        in_vec = VGroup(*[Square(side_length=0.4).set_fill(BLUE, opacity=1).set_stroke(WHITE, 1) for _ in range(4)]).arrange(DOWN, buff=0).shift(LEFT*5)
        in_lbl = Text("Input Token", font_size=24).next_to(in_vec, UP)
        weights = VGroup()
        w_lbls = VGroup()
        w_titles = ["W_Q", "W_K", "W_V"]
        y_pos = [2.5, 0, -2.5]
        for title, y in zip(w_titles, y_pos):
            grid = VGroup(*[Square(side_length=0.25).set_stroke(YELLOW, 2) for _ in range(12)]).arrange_in_grid(rows=4, cols=3, buff=0).move_to([0, y, 0])
            lbl = Text(title, font_size=24, color=YELLOW).next_to(grid, UP)
            weights.add(grid)
            w_lbls.add(lbl)
        outs = VGroup()
        out_lbls = VGroup()
        out_titles = ["Query", "Key", "Value"]
        for title, y in zip(out_titles, y_pos):
            vec = VGroup(*[Square(side_length=0.4).set_fill(RED, opacity=1).set_stroke(WHITE, 1) for _ in range(3)]).arrange(DOWN, buff=0).move_to([5, y, 0])
            lbl = Text(title, font_size=24, color=RED).next_to(vec, UP)
            outs.add(vec)
            out_lbls.add(lbl)
        arrows_1 = VGroup(*[Arrow(in_vec.get_right(), w.get_left(), buff=0.2, color=WHITE) for w in weights])
        arrows_2 = VGroup(*[Arrow(w.get_right(), o.get_left(), buff=0.2, color=WHITE) for w, o in zip(weights, outs)])
        self.play(Create(in_vec), Write(in_lbl))
        self.wait(0.5)
        self.play(FadeIn(weights), Write(w_lbls))
        self.play(GrowArrow(arrows_1[0]), GrowArrow(arrows_1[1]), GrowArrow(arrows_1[2]))
        copies = VGroup(*[in_vec.copy() for _ in range(3)])
        self.play(
            copies[0].animate.move_to(weights[0]).scale(0.5).set_opacity(0),
            copies[1].animate.move_to(weights[1]).scale(0.5).set_opacity(0),
            copies[2].animate.move_to(weights[2]).scale(0.5).set_opacity(0),
            run_time=1.5
        )
        self.play([w.animate.set_fill(YELLOW, 0.5).set_rate_func(there_and_back) for w in weights], run_time=0.5)
        self.play(GrowArrow(arrows_2[0]), GrowArrow(arrows_2[1]), GrowArrow(arrows_2[2]))
        self.play(FadeIn(outs), Write(out_lbls))
        self.play(Indicate(outs, color=RED))
        self.wait(2)
        
        
