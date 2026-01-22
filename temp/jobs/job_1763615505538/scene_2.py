
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        
        
        # Main Content
        # 1. Setup Vectors
        # Q: Query (Yellow)
        q_vec = Vector([1, 1, 0], color=YELLOW).shift(LEFT * 4 + UP * 0.5)
        q_label = MathTex("Q").next_to(q_vec, LEFT)
        # K: Keys (Blue) - K1 matches Q, K2 is orthogonal/different
        k1_vec = Vector([1, 1, 0], color=BLUE).shift(LEFT * 1.5 + UP * 1.5)
        k2_vec = Vector([1, -1, 0], color=BLUE).shift(LEFT * 1.5 + DOWN * 1.5)
        k_group = VGroup(k1_vec, k2_vec)
        k_labels = VGroup(MathTex("K_1").next_to(k1_vec, UP), MathTex("K_2").next_to(k2_vec, DOWN))
        # V: Values (Green)
        v1_vec = Vector([1.5, 0, 0], color=GREEN).next_to(k1_vec, RIGHT, buff=2)
        v2_vec = Vector([0, 1.5, 0], color=GREEN).next_to(k2_vec, RIGHT, buff=2)
        v_group = VGroup(v1_vec, v2_vec)
        v_labels = VGroup(MathTex("V_1").next_to(v1_vec, UP), MathTex("V_2").next_to(v2_vec, DOWN))
        # Initial State
        self.play(
            GrowArrow(q_vec), Write(q_label),
            GrowArrow(k_group), Write(k_labels),
            GrowArrow(v_group), Write(v_labels),
            run_time=1.5
        )
        # 2. Dot Product / Similarity (The Attention Score)
        # Draw lines from Q to K to symbolize dot product
        lines = VGroup(
            DashedLine(q_vec.get_end(), k1_vec.get_end(), color=YELLOW),
            DashedLine(q_vec.get_end(), k2_vec.get_end(), color=YELLOW)
        )
        # Scores: K1 is parallel (High), K2 is orthogonal (Low)
        score1 = MathTex(r"\approx 1.0").next_to(k1_vec, RIGHT).scale(0.8)
        score2 = MathTex(r"\approx 0.0").next_to(k2_vec, RIGHT).scale(0.8)
        self.play(Create(lines), run_time=0.5)
        self.play(
            Transform(lines[0], score1),
            Transform(lines[1], score2),
            Indicate(k1_vec, color=YELLOW), # Highlight the match
            run_time=1.5
        )
        # 3. Weighting Values (Scale V based on score)
        # V1 stays full size (weight 1.0), V2 shrinks to dot (weight 0.0)
        v1_weighted = v1_vec.copy().set_opacity(1)
        v2_weighted = v2_vec.copy().scale(0.01).set_opacity(0.2) # Effectively 0
        self.play(
            FadeOut(score1), FadeOut(score2),
            Transform(v1_vec, v1_weighted),
            Transform(v2_vec, v2_weighted),
            run_time=1.5
        )
        # 4. Weighted Sum (The Output)
        # Move scaled vectors to center to sum them
        # Since V2 is 0, the result is basically V1
        result_vec = v1_weighted.copy().move_to(RIGHT * 3)
        result_label = MathTex(r"\text{Attention}(Q, K, V)").next_to(result_vec, UP)
        plus = MathTex("+").move_to(result_vec.get_start() + LEFT)
        self.play(
            ReplacementTransform(v_group, result_vec),
            Write(result_label),
            run_time=1.5
        )
        self.wait(1)
        
        
