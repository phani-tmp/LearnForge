
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Deconstruct the internal calcu", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # 1. Setup Matrices (Q: 1x2, K_T: 2x3)
        # Query Vector
        q_matrix = Matrix([[1, 0]]).set_color(BLUE)
        q_label = MathTex("Q").next_to(q_matrix, UP).set_color(BLUE)
        # Key Matrix (Transposed)
        k_matrix = Matrix([[1, 0, 1], [0, 1, 1]]).set_color(YELLOW)
        k_label = MathTex("K^T").next_to(k_matrix, UP).set_color(YELLOW)
        # Operation Group
        mul_sign = MathTex(r"\cdot")
        operation = VGroup(q_matrix, mul_sign, k_matrix).arrange(RIGHT, buff=0.5)
        # Align labels after arranging matrices
        q_label.next_to(q_matrix, UP)
        k_label.next_to(k_matrix, UP)
        # 2. Animate Setup
        self.play(
            Write(q_label), FadeIn(q_matrix),
            Write(k_label), FadeIn(k_matrix),
            Write(mul_sign),
            run_time=1.5
        )
        # 3. Matrix Multiplication Logic
        # Highlight Q row and sweep across K columns
        row_rect = SurroundingRectangle(q_matrix.get_rows()[0], color=BLUE, buff=0.1)
        col_rect = SurroundingRectangle(k_matrix.get_columns()[0], color=YELLOW, buff=0.1)
        self.play(Create(row_rect), Create(col_rect), run_time=0.5)
        # Sweep animation
        self.play(
            col_rect.animate.move_to(k_matrix.get_columns()[2]),
            rate_func=linear,
            run_time=1.5
        )
        # 4. Result: Raw Scores
        # Result of [1,0] * [[1,0,1],[0,1,1]] = [1, 0, 1]
        scores = Matrix([[1, 0, 1]]).set_color(RED)
        scores_label = MathTex(r"\text{Scores}").next_to(scores, DOWN).set_color(RED)
        # Move operation up and show scores below
        all_calc = VGroup(operation, q_label, k_label, row_rect, col_rect)
        self.play(
            all_calc.animate.shift(UP * 1.5),
            FadeOut(row_rect), FadeOut(col_rect),
            run_time=1
        )
        # Show arrow and scores
        arrow = Arrow(start=operation.get_bottom(), end=scores.get_top(), buff=0.2)
        scores.next_to(arrow, DOWN)
        scores_label.next_to(scores, DOWN)
        self.play(GrowArrow(arrow), Write(scores), Write(scores_label))
        # 5. Softmax Normalization
        # Transform Scores [1, 0, 1] -> Softmax -> approx [0.4, 0.2, 0.4]
        probs = Matrix([[0.42, 0.16, 0.42]]).set_color(GREEN).move_to(scores)
        softmax_txt = MathTex(r"\text{Softmax}").scale(0.8).next_to(arrow, RIGHT)
        self.play(
            Write(softmax_txt),
            Transform(scores, probs),
            Transform(scores_label, MathTex(r"\text{Attention Weights}").next_to(probs, DOWN).set_color(GREEN)),
            run_time=2
        )
        self.wait(1)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
