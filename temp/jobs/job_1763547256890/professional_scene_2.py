
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Engaging intro
        title = Text("Illustrate the 'Softmax and Scale' proce", font_size=42, color=WHITE, weight=BOLD)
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
                title = Text("Softmax and Scale Attention", font_size=36, color=WHITE).to_edge(UP)
        self.play(Write(title))
        pos_left = LEFT * 3 + DOWN
        pos_mid = DOWN
        pos_right = RIGHT * 3 + DOWN
        val1 = Arrow(start=pos_left, end=pos_left + UP * 1.5, color=BLUE, buff=0)
        val2 = Arrow(start=pos_mid, end=pos_mid + UP * 1.5, color=BLUE, buff=0)
        val3 = Arrow(start=pos_right, end=pos_right + UP * 1.5, color=BLUE, buff=0)
        val_label = Text("Value Vectors (V)", font_size=24, color=BLUE).next_to(val2, DOWN, buff=0.5)
        self.play(Create(val1), Create(val2), Create(val3), FadeIn(val_label))
        w1 = Text("0.1", font_size=32, color=YELLOW).next_to(val1, UP)
        w2 = Text("0.8", font_size=32, color=YELLOW).next_to(val2, UP)
        w3 = Text("0.1", font_size=32, color=YELLOW).next_to(val3, UP)
        w_label = Text("Attention Weights (Softmax)", font_size=24, color=YELLOW).next_to(w2, UP, buff=1)
        self.play(FadeIn(w1), FadeIn(w2), FadeIn(w3), Write(w_label))
        self.wait(1)
        s_val1 = Arrow(start=pos_left, end=pos_left + UP * 0.3, color=YELLOW, buff=0)
        s_val2 = Arrow(start=pos_mid, end=pos_mid + UP * 2.5, color=YELLOW, buff=0)
        s_val3 = Arrow(start=pos_right, end=pos_right + UP * 0.3, color=YELLOW, buff=0)
        self.play(Transform(val1, s_val1), Transform(val2, s_val2), Transform(val3, s_val3), FadeOut(w1), FadeOut(w2), FadeOut(w3), FadeOut(w_label))
        plus1 = Text("+", font_size=40).move_to((pos_left + pos_mid) / 2 + UP * 0.5)
        plus2 = Text("+", font_size=40).move_to((pos_mid + pos_right) / 2 + UP * 0.5)
        self.play(FadeIn(plus1), FadeIn(plus2))
        final_vec = Arrow(start=DOWN, end=DOWN + UP * 3, color=RED, buff=0, stroke_width=8)
        final_text = Text("Context-Aware Output", font_size=30, color=RED).next_to(final_vec, RIGHT)
        self.play(ReplacementTransform(VGroup(val1, val2, val3, plus1, plus2), final_vec), FadeOut(val_label))
        self.play(Write(final_text))
        self.wait(2)
        
        # Clean outro
        self.play(
            FadeOut(title),
            *[FadeOut(mob) for mob in self.mobjects if mob != title and mob not in background_circles]
        )
        self.wait(0.5)
