
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("SLO 8: The Mathematics of Scal", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Create Matrix representations using geometric shapes
        # Q: N rows x d cols (Vertical Rectangle)
        q_matrix = Rectangle(height=2.5, width=1.2, color=BLUE, fill_opacity=0.5).shift(LEFT * 4.5)
        q_label = Text("Q", font_size=32).move_to(q_matrix)
        q_group = VGroup(q_matrix, q_label)
        # K: d rows x N cols (Horizontal Rectangle - representing Transpose)
        k_matrix = Rectangle(height=1.2, width=2.5, color=GREEN, fill_opacity=0.5).shift(LEFT * 1.5 + UP * 2.5)
        k_label = Text("K", font_size=32).move_to(k_matrix)
        k_group = VGroup(k_matrix, k_label)
        # V: N rows x d cols (Vertical Rectangle)
        v_matrix = Rectangle(height=2.5, width=1.2, color=YELLOW, fill_opacity=0.5).shift(LEFT * 1.5 + DOWN * 2.5)
        v_label = Text("V", font_size=32).move_to(v_matrix)
        v_group = VGroup(v_matrix, v_label)
        # Title
        title = Text("Scaled Dot-Product Attention", font_size=36).to_edge(UP)
        self.add(title)
        # Animation 1: Intro - Matrices fly in
        self.play(
            FadeIn(q_group, shift=RIGHT),
            FadeIn(k_group, shift=DOWN),
            FadeIn(v_group, shift=UP),
            run_time=1.0
        )
        # Animation 2: Dot Product (Q x K^T)
        # The result is an N x N matrix (Square)
        scores_matrix = Square(side_length=2.5, color=TEAL, fill_opacity=0.5).shift(LEFT * 1.5)
        scores_label = Text("Scores", font_size=28).move_to(scores_matrix)
        scores_group = VGroup(scores_matrix, scores_label)
        # Transform Q and K into Scores
        self.play(
            ReplacementTransform(q_group, scores_group),
            ReplacementTransform(k_group, scores_group),
            run_time=1.5
        )
        # Animation 3: Scaling
        # Visual: Flash text and slight color shift
        scale_text = Text("/ sqrt(d)", font_size=24).next_to(scores_group, RIGHT)
        self.play(Write(scale_text), run_time=0.5)
        self.play(
            scores_matrix.animate.set_fill(opacity=0.3), # Dim slightly
            FadeOut(scale_text),
            run_time=0.5
        )
        # Animation 4: Softmax
        # Visual: Transform to Probability Matrix (Red)
        probs_matrix = scores_matrix.copy().set_color(RED).set_fill(opacity=0.6)
        probs_label = Text("Softmax", font_size=28).move_to(probs_matrix)
        probs_group = VGroup(probs_matrix, probs_label)
        self.play(ReplacementTransform(scores_group, probs_group), run_time=1.0)
        # Animation 5: Weighted Sum (Probs x V)
        # Result is N x d (Vertical Rectangle, same shape as Q/V)
        output_matrix = Rectangle(height=2.5, width=1.2, color=PURPLE, fill_opacity=0.8).shift(RIGHT * 3.5)
        output_label = Text("Output", font_size=28).move_to(output_matrix)
        output_group = VGroup(output_matrix, output_label)
        # Move V to meet the Probability matrix
        self.play(
            v_group.animate.move_to(probs_group.get_center()),
            run_time=0.8
        )
        # Merge them into the final Output
        self.play(
            ReplacementTransform(probs_group, output_group),
            ReplacementTransform(v_group, output_group),
            run_time=1.2
        )
        self.wait(1)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
