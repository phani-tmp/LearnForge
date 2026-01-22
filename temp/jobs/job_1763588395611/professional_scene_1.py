
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        
        
        # Educational content
        title = Text("QKV Attention: Vector Retrieval", font_size=36).to_edge(UP)
        self.play(Write(title))
        origin = 2 * LEFT + 0.5 * DOWN
        query_vec = Arrow(start=origin, end=origin + 2 * RIGHT + 1.5 * UP, buff=0, color=BLUE, stroke_width=6)
        query_label = Text("Query", color=BLUE, font_size=24).next_to(query_vec.get_end(), LEFT)
        key_vec_1 = Arrow(start=origin, end=origin + 2.5 * RIGHT, buff=0, color=YELLOW)
        key_vec_2 = Arrow(start=origin, end=origin + 2.1 * RIGHT + 1.6 * UP, buff=0, color=YELLOW)
        key_vec_3 = Arrow(start=origin, end=origin + 0.5 * RIGHT + 2.5 * UP, buff=0, color=YELLOW)
        keys_label = Text("Keys", color=YELLOW, font_size=24).next_to(key_vec_1.get_end(), DOWN)
        self.play(GrowArrow(query_vec), Write(query_label))
        self.play(Create(key_vec_1), Create(key_vec_2), Create(key_vec_3), Write(keys_label))
        alignment_indicator = DashedLine(start=query_vec.get_end(), end=key_vec_2.get_end(), color=RED)
        self.play(Create(alignment_indicator))
        self.play(key_vec_2.animate.set_color(RED).scale(1.1), FadeOut(alignment_indicator))
        value_box = Square(side_length=1.0, color=WHITE, fill_color=WHITE, fill_opacity=0.2).next_to(key_vec_2.get_end(), UP)
        value_text = Text("Value", font_size=20).move_to(value_box)
        self.play(FadeIn(value_box), Write(value_text))
        result_loc = 4 * RIGHT
        self.play(Group(value_box, value_text).animate.move_to(result_loc))
        final_label = Text("Extracted Data", font_size=24).next_to(value_box, DOWN)
        self.play(Write(final_label))
        self.wait(1)
        
        
