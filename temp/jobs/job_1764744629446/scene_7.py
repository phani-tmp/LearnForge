
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("SLO 7: Scaled Dot-Product Atte", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Setup style
        self.camera.background_color = "#111111"  # Dark grey background
        # 1. Define Data Structures (Matrices)
        # Q: 2 rows, 3 cols
        # K: 2 rows, 3 cols (to be transposed)
        # V: 2 rows, 3 cols
        # Helper to create grid
        def create_matrix(rows, cols, color, label_text, pos):
            squares = VGroup(*[
                Square(side_length=0.6)
                .set_fill(color, opacity=0.7)
                .set_stroke(WHITE, 1.5) 
                for _ in range(rows * cols)
            ])
            squares.arrange_in_grid(rows=rows, cols=cols, buff=0)
            label = Text(label_text, font_size=32, color=WHITE).next_to(squares, UP, buff=0.2)
            group = VGroup(squares, label).move_to(pos)
            return group, squares, label
        # Create Q, K, V
        q_full, q_grid, q_lbl = create_matrix(2, 3, BLUE, "Query (Q)", LEFT * 4.5)
        k_full, k_grid, k_lbl = create_matrix(2, 3, TEAL, "Key (K)", LEFT * 0)
        v_full, v_grid, v_lbl = create_matrix(2, 3, GREEN, "Value (V)", RIGHT * 4.5)
        # 2. INTRO (0s - 2s)
        self.play(
            FadeIn(q_full, shift=DOWN), 
            FadeIn(k_full, shift=DOWN), 
            FadeIn(v_full, shift=DOWN), 
            run_time=1.5
        )
        self.wait(0.5)
        # 3. MATMUL Q x K^T (2s - 5s)
        # Prepare for Dot Product
        # Rotate K grid to represent Transpose (3x2)
        # Q (2x3) * K^T (3x2) -> Scores (2x2)
        # Move Q and K to center
        self.play(
            q_full.animate.move_to(LEFT * 2.5),
            v_full.animate.shift(RIGHT * 1), # Move V out of the way
            k_lbl.animate.set_opacity(0), # Hide K label for rotation
            k_grid.animate.rotate(-90 * DEGREES).move_to(LEFT * 0.5),
            run_time=1.0
        )
        # Create intermediate "Scores" matrix (2x2)
        scores_grid = VGroup(*[
            Square(side_length=0.8)
            .set_fill(YELLOW, opacity=0.5)
            .set_stroke(WHITE, 1.5)
            for _ in range(4)
        ]).arrange_in_grid(rows=2, cols=2, buff=0).move_to(LEFT * 1.5)
        scores_lbl = Text("QK'", font_size=24).next_to(scores_grid, UP)
        # Transform Q and K into Scores
        self.play(
            ReplacementTransform(q_grid, scores_grid),
            ReplacementTransform(k_grid, scores_grid),
            FadeOut(q_lbl),
            FadeIn(scores_lbl),
            run_time=1.5
        )
        # 4. SCALE (5s - 7s)
        # Show division by sqrt(d_k)
        scale_text = Text("/ √d", font_size=28).next_to(scores_grid, RIGHT, buff=0.1)
        self.play(Write(scale_text), run_time=0.8)
        # Visual effect: Shrink squares to represent scaling down values
        scaled_scores = scores_grid.copy().scale(0.85).set_fill(opacity=0.3)
        self.play(
            Transform(scores_grid, scaled_scores),
            run_time=1.0
        )
        # 5. SOFTMAX (7s - 9s)
        # Apply Softmax
        softmax_text = Text("Softmax", font_size=24, color=YELLOW).next_to(scores_grid, UP)
        # Visual effect: Change color to Orange (probabilities) and fill opacity up
        softmax_scores = scores_grid.copy().set_fill(ORANGE, opacity=0.9)
        self.play(
            ReplacementTransform(scores_lbl, softmax_text),
            FadeOut(scale_text),
            Transform(scores_grid, softmax_scores),
            run_time=1.5
        )
        # 6. OUTPUT (9s - 13s)
        # Multiply Softmax Scores (2x2) by Value (2x3) -> Output (2x3)
        # Move V close
        self.play(
            v_full.animate.move_to(RIGHT * 1.5),
            scores_grid.animate.move_to(LEFT * 1.5),
            softmax_text.animate.shift(LEFT * 1.5 + UP * 0.2), # Adjust label position
            run_time=1.0
        )
        # Create Output Matrix
        output_grid = VGroup(*[
            Square(side_length=0.6)
            .set_fill(PURPLE, opacity=1)
            .set_stroke(WHITE, 1.5)
            for _ in range(6)
        ]).arrange_in_grid(rows=2, cols=3, buff=0).move_to(DOWN * 1)
        output_lbl = Text("Attention Output", font_size=36, color=PURPLE).next_to(output_grid, DOWN)
        # Merge Softmax and V into Output
        self.play(
            ReplacementTransform(scores_grid, output_grid),
            ReplacementTransform(v_grid, output_grid),
            FadeOut(v_lbl),
            FadeOut(softmax_text),
            FadeIn(output_lbl),
            run_time=1.5
        )
        # Final Formula
        formula = Text("Attention(Q,K,V) = Softmax(QK' / √d) V", font_size=32)
        formula.to_edge(UP)
        self.play(Write(formula), run_time=1.0)
        self.wait(0.5)
        
        # Dynamic Duration Hold
        # We wait for the specific audio duration passed by the engine
        self.wait(12.976)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
