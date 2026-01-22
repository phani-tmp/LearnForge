
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Engaging intro
        title = Text("Demonstrate the geometric transformation", font_size=42, color=WHITE, weight=BOLD)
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
                title = Text("Attention Mechanism: Q, K, V Transformation", font_size=36).to_edge(UP)
        self.play(Write(title))
        input_origin = LEFT * 3
        input_vec = Arrow(start=input_origin + DOWN, end=input_origin + UP, color=WHITE, buff=0)
        input_lbl = Text("Input", font_size=24).next_to(input_vec, LEFT)
        self.play(GrowArrow(input_vec), FadeIn(input_lbl))
        q_vec = Arrow(start=input_origin, end=input_origin + RIGHT*2 + UP, color=BLUE, buff=0)
        k_vec = Arrow(start=input_origin, end=input_origin + RIGHT*2, color=YELLOW, buff=0)
        v_vec = Arrow(start=input_origin, end=input_origin + RIGHT*2 + DOWN, color=RED, buff=0)
        q_lbl = Text("Query", color=BLUE, font_size=20).next_to(q_vec.get_end(), UP)
        k_lbl = Text("Key", color=YELLOW, font_size=20).next_to(k_vec.get_end(), RIGHT)
        v_lbl = Text("Value", color=RED, font_size=20).next_to(v_vec.get_end(), DOWN)
        self.play(Transform(input_vec, k_vec), Create(q_vec), Create(v_vec), FadeOut(input_lbl))
        self.play(Write(q_lbl), Write(k_lbl), Write(v_lbl))
        self.wait(0.5)
        self.play(FadeOut(v_vec), FadeOut(v_lbl), FadeOut(input_vec), FadeOut(k_lbl))
        self.play(q_vec.animate.move_to(LEFT * 1 + DOWN * 1), q_lbl.animate.next_to(LEFT * 1, UP))
        k2_vec = Arrow(start=RIGHT * 1 + DOWN * 1, end=RIGHT * 3 + UP * 0.5, color=YELLOW, buff=0)
        k2_lbl = Text("Key (Token 2)", color=YELLOW, font_size=20).next_to(k2_vec.get_end(), RIGHT)
        self.play(Create(k2_vec), Write(k2_lbl))
        dot_line = DashedLine(start=q_vec.get_end(), end=k2_vec.get_end(), color=WHITE)
        self.play(Create(dot_line))
        score_text = Text("Relevance Score", color=WHITE, font_size=24).next_to(dot_line, UP)
        self.play(Write(score_text), q_vec.animate.set_color(GREEN), k2_vec.animate.set_color(GREEN))
        self.wait(2)
        
        # Clean outro
        self.play(
            FadeOut(title),
            *[FadeOut(mob) for mob in self.mobjects if mob != title and mob not in background_circles]
        )
        self.wait(0.5)
