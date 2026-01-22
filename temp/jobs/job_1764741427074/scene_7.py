
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("SLO 7: The Core Mechanism: Sca", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Setup geometric representations of matrices
        # Q (Query): N x d_k (represented as Tall Rectangle)
        q_matrix = Rectangle(height=2.5, width=1.0, color=BLUE, fill_opacity=0.6)
        q_text = Text("Q", font_size=40).move_to(q_matrix)
        q_group = VGroup(q_matrix, q_text).shift(LEFT * 4)
        # K^T (Key Transposed): d_k x N (represented as Wide Rectangle)
        k_matrix = Rectangle(height=1.0, width=2.5, color=TEAL, fill_opacity=0.6)
        k_text = Text("K", font_size=40).move_to(k_matrix)
        k_group = VGroup(k_matrix, k_text).shift(LEFT * 1.5)
        # V (Value): N x d_v (represented as Tall Rectangle)
        v_matrix = Rectangle(height=2.5, width=1.0, color=YELLOW, fill_opacity=0.6)
        v_text = Text("V", font_size=40).move_to(v_matrix)
        v_group = VGroup(v_matrix, v_text).shift(RIGHT * 3.5)
        # 1. Introduce components
        self.play(
            FadeIn(q_group, shift=UP),
            FadeIn(k_group, shift=UP),
            FadeIn(v_group, shift=UP),
            run_time=1.0
        )
        # 2. Dot Product (Q x K^T)
        # Result is N x N (Square)
        dot_product_box = Square(side_length=2.5, color=RED, fill_opacity=0.6).move_to(LEFT * 2.75)
        dot_label = Text("Scores", font_size=24).move_to(dot_product_box)
        op_text = Text("Dot Product", font_size=24, color=GREY_A).next_to(dot_product_box, UP)
        self.play(
            ReplacementTransform(q_group, dot_product_box),
            ReplacementTransform(k_group, dot_product_box),
            FadeIn(dot_label),
            FadeIn(op_text),
            run_time=1.5
        )
        # 3. Scaling (Divide by sqrt(d_k))
        # Visual: Shrink the box slightly to represent division
        scaled_box = dot_product_box.copy().scale(0.85).set_color(ORANGE)
        scale_label = Text("Scaled", font_size=24).move_to(scaled_box)
        scale_op = Text("Scale", font_size=24, color=GREY_A).move_to(op_text)
        self.play(
            Transform(dot_product_box, scaled_box),
            Transform(dot_label, scale_label),
            Transform(op_text, scale_op),
            run_time=1.0
        )
        # 4. Softmax
        # Visual: Change color to green (standard "good/normalized" color)
        softmax_box = scaled_box.copy().set_color(GREEN)
        softmax_label = Text("Probs", font_size=24).move_to(softmax_box)
        softmax_op = Text("Softmax", font_size=24, color=GREY_A).move_to(op_text)
        self.play(
            Transform(dot_product_box, softmax_box),
            Transform(dot_label, softmax_label),
            Transform(op_text, softmax_op),
            run_time=1.0
        )
        # 5. Multiply by V
        # Move V next to the probabilities
        self.play(
            v_group.animate.next_to(dot_product_box, RIGHT, buff=0.2),
            FadeOut(op_text),
            run_time=0.8
        )
        # 6. Final Attention Output
        # (N x N) * (N x d_v) -> (N x d_v) (Tall Rectangle like Q and V)
        final_matrix = Rectangle(height=2.5, width=1.0, color=PURPLE, fill_opacity=0.8).move_to(LEFT * 1.5)
        final_text = Text("Attention", font_size=30).move_to(final_matrix)
        self.play(
            ReplacementTransform(VGroup(dot_product_box, dot_label), final_matrix),
            ReplacementTransform(v_group, final_matrix),
            FadeIn(final_text),
            run_time=1.5
        )
        self.wait(1)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
