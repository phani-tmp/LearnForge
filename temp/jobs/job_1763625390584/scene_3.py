
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Scene 3: Demonstrate the Scale", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # 1. Setup Query (Q) and Key (K) matrices on the left
        q_rect = Rectangle(width=1, height=1.5, color=BLUE, fill_opacity=0.5).shift(LEFT*5 + UP*1)
        q_text = Text("Q", color=WHITE, font_size=36).move_to(q_rect)
        q_group = VGroup(q_rect, q_text)
        k_rect = Rectangle(width=1.5, height=1, color=GREEN, fill_opacity=0.5).shift(LEFT*5 + DOWN*1)
        k_text = Text("K", color=WHITE, font_size=36).move_to(k_rect)
        k_group = VGroup(k_rect, k_text)
        # 2. Setup Dot Product Result (Scores) in the center
        score_rect = Square(side_length=1.5, color=RED, fill_opacity=0.5).shift(LEFT*1)
        score_text = Text("Scores", font_size=24, color=WHITE).move_to(score_rect)
        score_group = VGroup(score_rect, score_text)
        # Connectors for Dot Product
        arrow_q = Arrow(start=q_rect.get_right(), end=score_rect.get_left(), color=BLUE, buff=0.1)
        arrow_k = Arrow(start=k_rect.get_right(), end=score_rect.get_left(), color=GREEN, buff=0.1)
        # 3. Setup Softmax Transformation
        softmax_label = Text("Softmax", font_size=24, color=WHITE).next_to(score_rect, UP)
        probs_rect = Square(side_length=1.5, color=WHITE, fill_opacity=0.2).move_to(score_rect)
        probs_text = Text("Probs", font_size=24, color=WHITE).move_to(probs_rect)
        probs_group = VGroup(probs_rect, probs_text)
        # 4. Setup Value (V) Matrix
        v_rect = Rectangle(width=1, height=1.5, color=YELLOW, fill_opacity=0.5).shift(RIGHT*1.5 + UP*1.5)
        v_text = Text("V", color=WHITE, font_size=36).move_to(v_rect)
        v_group = VGroup(v_rect, v_text)
        # 5. Setup Final Weighted Sum (Output)
        out_rect = Rectangle(width=1, height=1.5, color=BLUE, fill_opacity=0.8).shift(RIGHT*5)
        out_text = Text("Output", font_size=24, color=WHITE).move_to(out_rect)
        out_group = VGroup(out_rect, out_text)
        # Connectors for Final Calculation
        arrow_probs = Arrow(start=probs_rect.get_right(), end=out_rect.get_left(), color=WHITE, buff=0.1)
        arrow_v = Arrow(start=v_rect.get_right(), end=out_rect.get_left(), color=YELLOW, buff=0.1)
        # --- Animation Sequence (Total ~7.5s) ---
        # Step 1: Matrix Multiplication Q x K (1.5s)
        self.play(FadeIn(q_group), FadeIn(k_group), run_time=0.5)
        self.play(
            Create(arrow_q), 
            Create(arrow_k), 
            FadeIn(score_group), 
            run_time=1.0
        )
        # Step 2: Softmax Normalization (2.0s)
        self.play(Write(softmax_label), run_time=0.5)
        self.play(
            Transform(score_group, probs_group),
            Indicate(softmax_label, color=RED),
            run_time=1.5
        )
        # Step 3: Weighting with Value Matrix (V) (2.5s)
        self.play(FadeIn(v_group), run_time=0.5)
        self.play(
            Create(arrow_probs),
            Create(arrow_v),
            FadeIn(out_group),
            run_time=2.0
        )
        # Final Hold (1.5s)
        self.wait(1.5)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
