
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
        # NO HEADER - Handled by UI
        
        # Main Content
        # SLO 7: The Mathematics of Scaled Dot-Product Attention - Part 2
        # Visualizing Q x K^T -> Raw Attention Scores
        def create_grid(rows, cols, color, cell_size=0.6):
            squares = [
                Square(side_length=cell_size)
                .set_stroke(WHITE, 1.5)
                .set_fill(color, 0.3) 
                for _ in range(rows * cols)
            ]
            grid = VGroup(*squares).arrange_in_grid(rows=rows, cols=cols, buff=0)
            return grid
        # Define Matrix dimensions
        # Sequence length = 4, Head Dimension = 3
        SEQ_LEN = 4
        DIM = 3
        # 1. Setup Matrices
        # Q is (Seq, Dim) = 4x3
        matrix_q = create_grid(SEQ_LEN, DIM, BLUE)
        label_q = Text("Query (Q)", font_size=24, color=BLUE).next_to(matrix_q, UP)
        group_q = VGroup(matrix_q, label_q)
        # K_T is (Dim, Seq) = 3x4
        matrix_k_t = create_grid(DIM, SEQ_LEN, TEAL)
        label_k = Text("Key Transposed (K^T)", font_size=24, color=TEAL).next_to(matrix_k_t, UP)
        group_k = VGroup(matrix_k_t, label_k)
        # Result is (Seq, Seq) = 4x4
        matrix_scores = create_grid(SEQ_LEN, SEQ_LEN, YELLOW)
        # Initialize result invisible
        matrix_scores.set_opacity(0)
        label_scores = Text("Raw Attention Scores", font_size=24, color=YELLOW).next_to(matrix_scores, DOWN)
        # 2. Positioning for Matrix Multiplication Visual
        # Q on the left, K^T on top, Result in the intersection
        # Center the Result first
        matrix_scores.move_to(ORIGIN)
        # Position Q to the left of Result
        matrix_q.next_to(matrix_scores, LEFT, buff=0.5)
        # Align rows of Q with rows of Result
        matrix_q.match_y(matrix_scores)
        label_q.next_to(matrix_q, UP) # Re-adjust label
        # Position K^T above Result
        matrix_k_t.next_to(matrix_scores, UP, buff=0.5)
        # Align cols of K^T with cols of Result
        matrix_k_t.match_x(matrix_scores)
        label_k.next_to(matrix_k_t, UP) # Re-adjust label
        # 3. Animation Sequence
        # Scene Start
        self.play(
            FadeIn(group_q, shift=RIGHT),
            FadeIn(group_k, shift=DOWN),
            run_time=2.0
        )
        # Narration: "First, we perform a matrix multiplication..."
        # Visual: Highlight Row 0 of Q and Col 0 of K^T
        row_0_q = VGroup(*matrix_q[0:3]) # First 3 cells (3 cols)
        col_0_k = VGroup(*[matrix_k_t[i] for i in [0, 4, 8]]) # 0, 4, 8 indices for col 0
        rect_q = SurroundingRectangle(row_0_q, color=YELLOW, buff=0.05)
        rect_k = SurroundingRectangle(col_0_k, color=YELLOW, buff=0.05)
        self.play(
            Create(rect_q),
            Create(rect_k),
            run_time=1.5
        )
        # Visual: Show them converging to the first cell of Result
        target_cell = matrix_scores[0]
        target_rect = SurroundingRectangle(target_cell, color=YELLOW, buff=0.05)
        self.play(
            ReplacementTransform(rect_q, target_rect),
            ReplacementTransform(rect_k, target_rect),
            run_time=1.5
        )
        # Narration: "...calculates a raw score representing how similar..."
        # Reveal the full grid structure
        self.play(
            FadeOut(target_rect),
            FadeIn(matrix_scores),
            run_time=1.5
        )
        # 4. Heatmap Effect
        # Define intensities (Diagonal dominance for realism)
        intensities = [
            0.9, 0.2, 0.1, 0.1,  # Row 1
            0.2, 0.8, 0.3, 0.1,  # Row 2
            0.1, 0.3, 0.9, 0.2,  # Row 3
            0.1, 0.1, 0.2, 0.8   # Row 4
        ]
        # Create animations to change opacity
        heatmap_anims = []
        for i, cell in enumerate(matrix_scores):
            # Calculate color based on intensity
            # Interpolate between BLACK (0) and YELLOW (1)
            new_opacity = intensities[i]
            heatmap_anims.append(
                cell.animate.set_fill(YELLOW, opacity=new_opacity)
            )
        self.play(
            *heatmap_anims,
            run_time=3.0
        )
        # 5. Final Label
        self.play(
            Write(label_scores),
            run_time=2.0
        )
        # Hold for final narration
        self.wait(2.1)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 13.604
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
