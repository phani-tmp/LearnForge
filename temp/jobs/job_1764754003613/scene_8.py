
from manim import *
import numpy as np
import random
import math

# Optional imports (will work if installed)
try:
    from manim_physics import *
except ImportError:
    pass
try:
    from manim_ml.neural_network import NeuralNetwork, FeedForwardLayer
except ImportError:
    pass

class MyScene(MovingCameraScene):
    def construct(self):
        # Header setup
        header = Text("SLO 8: Scaled Dot-Product Atte", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # SLO 8: Scaled Dot-Product Attention
        # Visualizing the flow from Query/Key dot products to Weighted Value Summation
        # 1. SETUP OBJECTS
        # ----------------
        # Dimensions
        d_k = 3  # Dimension of vector
        n_seq = 4 # Number of keys/values
        # Colors (Strictly allowed: BLUE, GREEN, YELLOW, RED, WHITE)
        C_QUERY = BLUE
        C_KEY = RED      # Replaced TEAL
        C_VALUE = GREEN
        C_SCORE = YELLOW
        C_OUTPUT = WHITE # Replaced PURPLE
        # 1a. The Query Vector (1 x 3)
        q_group = VGroup(*[Square(side_length=0.5) for _ in range(d_k)])
        q_group.arrange(RIGHT, buff=0)
        q_group.set_fill(C_QUERY, opacity=0.8).set_stroke(WHITE, 1)
        q_label = Text("Q", font_size=24, color=C_QUERY).next_to(q_group, LEFT)
        query_obj = VGroup(q_group, q_label).to_corner(UL).shift(DOWN*0.5, RIGHT*1)
        # 1b. The Key Matrix Transposed (3 x 4) - Visualized as 4 columns of height 3
        k_cols = VGroup()
        for i in range(n_seq):
            col = VGroup(*[Square(side_length=0.5) for _ in range(d_k)])
            col.arrange(DOWN, buff=0)
            col.set_fill(C_KEY, opacity=0.5).set_stroke(WHITE, 1)
            k_cols.add(col)
        k_cols.arrange(RIGHT, buff=0.5)
        k_label = Text("K (Transposed)", font_size=24, color=C_KEY).next_to(k_cols, UP)
        key_obj = VGroup(k_cols, k_label).next_to(query_obj, RIGHT, buff=2)
        # 1c. The Score Container (Vertical stack)
        # Using VGroup arrange instead of Axes to simplify
        raw_scores = VGroup()
        for i in range(n_seq):
            bar = Rectangle(height=0.4, width=0.1, fill_color=C_SCORE, fill_opacity=0.8, stroke_width=0)
            raw_scores.add(bar)
        raw_scores.arrange(DOWN, buff=0.3)
        raw_scores.next_to(key_obj, RIGHT, buff=2)
        # Store the left edge x-coordinate for alignment
        score_left_edge = raw_scores.get_left()[0]
        score_label = Text("Scores", font_size=20, color=C_SCORE).next_to(raw_scores, UP)
        # 1d. The Value Matrix (4 rows of 1x3 vectors)
        v_rows = VGroup()
        for i in range(n_seq):
            row = VGroup(*[Square(side_length=0.5) for _ in range(d_k)])
            row.arrange(RIGHT, buff=0)
            row.set_fill(C_VALUE, opacity=0.3).set_stroke(WHITE, 1) # Low opacity initially
            v_rows.add(row)
        v_rows.arrange(DOWN, buff=0.2)
        v_label = Text("V", font_size=24, color=C_VALUE).next_to(v_rows, LEFT)
        value_obj = VGroup(v_rows, v_label).next_to(raw_scores, RIGHT, buff=2)
        # 2. ANIMATION SEQUENCE
        # ---------------------
        # Scene Start
        self.play(
            FadeIn(query_obj),
            FadeIn(key_obj),
            run_time=1.5
        )
        # Step 1: Dot Product (Sliding Q over K)
        # Create a ghost of Q to slide
        q_ghost = q_group.copy().set_opacity(0.5)
        self.add(q_ghost)
        # Random "dot product" magnitudes for visualization
        dot_magnitudes = [1.5, 0.5, 2.2, 0.8]
        for i in range(n_seq):
            target_col = k_cols[i]
            # Move ghost Q to overlap with current K column (rotate to match column orientation)
            self.play(
                q_ghost.animate.rotate(-90*DEGREES).move_to(target_col.get_center()),
                run_time=0.4
            )
            # Flash indicates calculation
            self.play(Indicate(target_col, color=YELLOW, scale_factor=1.1), run_time=0.2)
            # Grow the score bar
            # We use the score_left_edge to align bars to the left
            target_width = dot_magnitudes[i]
            # Define alignment point (left edge of the original group)
            align_point = np.array([score_left_edge, raw_scores[i].get_y(), 0])
            self.play(
                raw_scores[i].animate.stretch_to_fit_width(target_width).move_to(align_point + np.array([target_width/2, 0, 0])),
                FadeIn(raw_scores[i]), # Fixed: Always FadeIn the bar
                run_time=0.3
            )
            # Reset ghost for next (rotate back)
            if i < n_seq - 1:
                self.play(q_ghost.animate.rotate(90*DEGREES), run_time=0.1)
        self.play(FadeOut(q_ghost), FadeIn(score_label), run_time=0.5)
        # Step 2: Scaling (Shrink scores)
        scale_text = Text("/ sqrt(d)", font_size=18, color=WHITE).next_to(raw_scores, DOWN)
        self.play(FadeIn(scale_text), run_time=0.5)
        # Animate shrinking
        anims = []
        for bar in raw_scores:
            new_width = bar.width * 0.6
            align_point = np.array([score_left_edge, bar.get_y(), 0])
            anims.append(bar.animate.stretch_to_fit_width(new_width).move_to(align_point + np.array([new_width/2, 0, 0])))
        self.play(*anims, run_time=1.5)
        self.play(FadeOut(scale_text), run_time=0.5)
        # Step 3: Softmax (Normalize)
        softmax_label = Text("Softmax", font_size=20, color=C_SCORE).move_to(score_label)
        # Calculate visual probabilities (just distinct lengths that look like probs)
        probs = [0.2, 0.1, 0.6, 0.1]
        max_bar_width = 1.5
        softmax_anims = []
        for bar, p in zip(raw_scores, probs):
            new_width = p * max_bar_width + 0.05
            align_point = np.array([score_left_edge, bar.get_y(), 0])
            softmax_anims.append(
                bar.animate.stretch_to_fit_width(new_width).move_to(align_point + np.array([new_width/2, 0, 0])).set_color(C_SCORE)
            )
        self.play(
            Transform(score_label, softmax_label),
            *softmax_anims,
            run_time=1.5
        )
        # Step 4: Weighting Values
        self.play(FadeIn(value_obj), run_time=1.0)
        # Move scores to Value rows to act as weights
        weight_arrows = VGroup()
        for i in range(n_seq):
            # Create an arrow from score to V-row
            arrow = Arrow(start=raw_scores[i].get_right(), end=v_rows[i].get_left(), buff=0.1, color=C_SCORE, stroke_width=2)
            weight_arrows.add(arrow)
        self.play(Create(weight_arrows), run_time=1.0)
        # Apply weights: V rows change opacity and length based on probs
        anims = []
        for i in range(n_seq):
            p = probs[i]
            # Opacity represents the "Attention" focus
            anims.append(v_rows[i].animate.set_fill(opacity=0.9 if p > 0.1 else 0.2).set_stroke(opacity=0.9 if p > 0.1 else 0.2))
            # Length represents the mathematical scaling - horizontal stretch
            anims.append(v_rows[i].animate.stretch_to_fit_width(v_rows[i].width * (0.5 + p)))
        self.play(*anims, FadeOut(weight_arrows), run_time=2.0)
        # Step 5: Summation (The Weighted Sum)
        # Collapsing all V rows into one Output vector
        output_box = Rectangle(height=0.8, width=2.0, color=C_OUTPUT).move_to(value_obj)
        output_label = Text("Output", font_size=24, color=C_OUTPUT).next_to(output_box, UP)
        # Animate all rows moving to the center and merging
        merge_point = v_rows.get_center()
        self.play(
            FadeOut(v_label),
            FadeOut(score_label),
            FadeOut(raw_scores),
            *[row.animate.move_to(merge_point).set_opacity(0) for row in v_rows],
            run_time=1.5
        )
        # Final Output Reveal
        final_vec = VGroup(*[Square(side_length=0.6) for _ in range(d_k)])
        final_vec.arrange(RIGHT, buff=0)
        final_vec.set_fill(C_OUTPUT, opacity=1).set_stroke(WHITE, 1)
        final_vec.move_to(merge_point)
        self.play(
            ReplacementTransform(v_rows, final_vec),
            FadeIn(output_label),
            run_time=1.0
        )
        # Final hold
        self.wait(1)
        
        # Dynamic Duration Hold
        # We wait for the specific audio duration passed by the engine
        self.wait(16.744)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
