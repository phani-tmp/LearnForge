
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("SLO 6: The Core Algorithm: Sca", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Setup: Create geometric representations of matrices Q, K, V
        # Q (Query): Blue Rectangle
        q_rect = Rectangle(height=3, width=1, color=BLUE, fill_opacity=0.6).shift(LEFT * 4)
        q_label = Text("Q", font_size=32, color=WHITE).move_to(q_rect)
        # K (Key): Teal Rectangle
        k_rect = Rectangle(height=3, width=1, color=TEAL, fill_opacity=0.6).shift(LEFT * 2)
        k_label = Text("K", font_size=32, color=WHITE).move_to(k_rect)
        # V (Value): Yellow Rectangle
        v_rect = Rectangle(height=3, width=1, color=YELLOW, fill_opacity=0.6).shift(RIGHT * 4)
        v_label = Text("V", font_size=32, color=WHITE).move_to(v_rect)
        # Intermediate: Scores Matrix (Square) - Result of Q * K^T
        scores_rect = Square(side_length=3, color=PURPLE, fill_opacity=0.6)
        scores_label = Text("Scores", font_size=24, color=WHITE).move_to(scores_rect)
        # Scaling visual element
        scale_text = Text("/ sqrt(d)", font_size=24, color=GREY_A).next_to(scores_rect, DOWN)
        # Softmax state: Green Square
        softmax_label = Text("Probabilities", font_size=24, color=WHITE).move_to(scores_rect)
        # Final Output: Orange Rectangle (same shape as V)
        output_rect = Rectangle(height=3, width=1, color=ORANGE, fill_opacity=0.6)
        output_label = Text("Attention", font_size=24, color=WHITE).move_to(output_rect)
        # --- Animation Sequence ---
        # 1. Introduce the components
        self.add(q_rect, q_label, k_rect, k_label, v_rect, v_label)
        self.wait(0.5)
        # 2. Dot Product: Q and K merge into Scores
        # K rotates to imply transpose operation (1x3 vector vs 3x1)
        self.play(
            q_rect.animate.move_to(LEFT * 0.5),
            q_label.animate.move_to(LEFT * 0.5),
            k_rect.animate.rotate(PI/2).move_to(UP * 0.5),
            k_label.animate.move_to(UP * 0.5).set_opacity(0),
            run_time=1.0
        )
        # Morph into the square matrix
        self.play(
            ReplacementTransform(VGroup(q_rect, k_rect), scores_rect),
            ReplacementTransform(q_label, scores_label),
            run_time=0.5
        )
        # 3. Scaling: Shrink the square slightly
        self.play(
            scores_rect.animate.scale(0.8),
            FadeIn(scale_text),
            run_time=0.8
        )
        # 4. Softmax: Change color to Green
        self.play(
            scores_rect.animate.set_color(GREEN),
            ReplacementTransform(scores_label, softmax_label),
            FadeOut(scale_text),
            run_time=0.8
        )
        # 5. Weighted Sum: Multiply Probabilities by V
        # Move V next to the Probabilities matrix
        self.play(
            v_rect.animate.next_to(scores_rect, RIGHT, buff=0.1),
            v_label.animate.next_to(scores_rect, RIGHT, buff=0.1),
            run_time=1.0
        )
        # Merge them into the final Attention output
        self.play(
            ReplacementTransform(VGroup(scores_rect, v_rect), output_rect),
            ReplacementTransform(VGroup(softmax_label, v_label), output_label),
            run_time=1.5
        )
        self.wait(1.0)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
