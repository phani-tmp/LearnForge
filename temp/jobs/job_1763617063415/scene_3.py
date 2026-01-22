
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Trace the mathematical flow fr", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # 1. Define the stages of the equation
        # Q * K^T
        step1 = MathTex("Q", "\\cdot", "K^T").scale(2)
        # Scaling: (Q * K^T) / sqrt(d_k)
        step2 = MathTex("\\frac{", "Q", "\\cdot", "K^T", "}", "{", "\\sqrt{d_k}", "}").scale(2)
        # Softmax: softmax(...)
        step3 = MathTex("\\text{softmax}", "\\left(", "\\frac{Q \\cdot K^T}{\\sqrt{d_k}}", "\\right)").scale(1.5)
        # Aggregation: softmax(...) * V
        step4 = MathTex("\\text{softmax}", "\\left(", "\\frac{Q \\cdot K^T}{\\sqrt{d_k}}", "\\right)", "\\cdot", "V").scale(1.5)
        # Color coding for visual tracking
        for tex in [step1, step2, step3, step4]:
            tex.set_color_by_tex("Q", BLUE)
            tex.set_color_by_tex("K", GREEN)
            tex.set_color_by_tex("V", RED)
        # 2. Animation Sequence (Total ~8 seconds)
        # MatMul: Show Q and K interacting
        self.play(Write(step1), run_time=1)
        self.wait(0.5)
        # Scaling: Transform to fraction
        self.play(TransformMatchingShapes(step1, step2), run_time=1.5)
        # Softmax: Apply probability distribution
        self.play(TransformMatchingShapes(step2, step3), run_time=1.5)
        # Aggregation: Weighted sum with V
        self.play(TransformMatchingTex(step3, step4), run_time=1.5)
        # Highlight the final result
        rect = SurroundingRectangle(step4, color=YELLOW, buff=0.2)
        self.play(Create(rect), run_time=1)
        self.wait(1)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
