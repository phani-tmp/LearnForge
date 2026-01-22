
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
        # 1. Setup Data and Objects
        # Probability Matrix Data (Focus on first row: Low, High, Low, Low)
        p_rows = 4
        p_cols = 4
        cell_size = 0.8
        p_values = [
            ["0.1", "0.8", "0.05", "0.05"],  # The active row
            ["0.2", "0.3", "0.1", "0.4"],
            ["0.0", "0.1", "0.9", "0.0"],
            ["0.3", "0.3", "0.2", "0.2"]
        ]
        # Create Probability Matrix Group
        p_matrix_group = VGroup()
        p_cells = VGroup()
        p_texts = VGroup()
        for i in range(p_rows):
            for j in range(p_cols):
                # Cell background
                cell = Square(side_length=cell_size)
                cell.set_stroke(WHITE, 1)
                cell.set_fill(BLUE_E, 0.5)
                cell.move_to(np.array([j * cell_size, -i * cell_size, 0]))
                # Text value
                txt = Text(p_values[i][j], font="Arial", font_size=16)
                txt.move_to(cell.get_center())
                p_cells.add(cell)
                p_texts.add(txt)
        p_matrix_group.add(p_cells, p_texts)
        p_matrix_group.move_to(LEFT * 4)
        # Labels
        p_label = Text("Probabilities (P)", font="Arial", font_size=24, color=BLUE)
        p_label.next_to(p_matrix_group, UP)
        # Create Value Matrix (Represented as horizontal bars/vectors)
        # Colors representing different information (words)
        v_colors = [RED, GREEN, YELLOW, PURPLE]
        v_matrix_group = VGroup()
        v_vectors = VGroup()
        vector_width = 2.5
        vector_height = 0.6
        for i in range(4):
            vec = Rectangle(width=vector_width, height=vector_height)
            vec.set_stroke(WHITE, 1)
            vec.set_fill(v_colors[i], 0.6)
            vec.move_to(np.array([0, -i * (vector_height + 0.2), 0]))
            v_vectors.add(vec)
        v_matrix_group.add(v_vectors)
        v_matrix_group.move_to(LEFT * 0.5)
        # Align V matrix vertically with P matrix
        v_matrix_group.match_y(p_matrix_group)
        v_label = Text("Values (V)", font="Arial", font_size=24, color=GREEN)
        v_label.next_to(v_matrix_group, UP)
        # 2. Animation Sequence
        # Step 1: Introduce Matrices (2 seconds)
        self.play(
            FadeIn(p_matrix_group),
            Write(p_label),
            FadeIn(v_matrix_group),
            Write(v_label),
            run_time=2
        )
        # Step 2: Highlight the operation (Focus on Row 1 of P and all V)
        # Extract the weights from Row 1 of P
        row_idx = 0
        active_row_cells = VGroup(*[p_cells[i] for i in range(row_idx*4, (row_idx+1)*4)])
        active_row_texts = VGroup(*[p_texts[i] for i in range(row_idx*4, (row_idx+1)*4)])
        highlight_box = Rectangle(width=p_cols*cell_size + 0.2, height=cell_size + 0.2)
        highlight_box.set_stroke(YELLOW, 3)
        highlight_box.move_to(active_row_cells.get_center())
        self.play(Create(highlight_box), run_time=1)
        # Create copies of weights to move towards Value vectors
        weights = active_row_texts.copy()
        target_positions = []
        for i, vec in enumerate(v_vectors):
            # Position weights to the left of each value vector
            target_pos = vec.get_left() + LEFT * 0.5
            target_positions.append(target_pos)
        self.play(
            *[weights[i].animate.move_to(target_positions[i]).scale(1.2).set_color(YELLOW) 
              for i in range(4)],
            run_time=2
        )
        # Step 3: Weighted Sum / Scaling (Drowning out noise)
        # Logic: High weight (0.8, Green) grows/stays bright. Low weights fade/shrink.
        # Index 1 is the high weight (0.8), others are noise.
        transforms = []
        # Process Index 0 (0.1, Red) - Noise
        transforms.append(v_vectors[0].animate.set_opacity(0.2).scale(0.5))
        # Process Index 1 (0.8, Green) - Signal
        transforms.append(v_vectors[1].animate.set_opacity(1.0).scale(1.1).set_stroke(YELLOW, 2))
        # Process Index 2 (0.05, Yellow) - Noise
        transforms.append(v_vectors[2].animate.set_opacity(0.1).scale(0.3))
        # Process Index 3 (0.05, Purple) - Noise
        transforms.append(v_vectors[3].animate.set_opacity(0.1).scale(0.3))
        # Animate the "Weighted Sum" logic
        self.play(
            *transforms,
            FadeOut(weights), # Weights are absorbed into the vectors
            run_time=2.5
        )
        # Step 4: Merge into Result (The Output Vector)
        # Create the result object (mostly Green, representing the weighted sum)
        result_vector = Rectangle(width=vector_width, height=vector_height)
        result_vector.set_stroke(WHITE, 2)
        result_vector.set_fill(GREEN, 0.9) # Dominant color
        result_vector.move_to(RIGHT * 4)
        result_vector.match_y(v_matrix_group)
        result_label = Text("Output", font="Arial", font_size=24, color=WHITE)
        result_label.next_to(result_vector, UP)
        # Arrows merging
        arrows = VGroup()
        for vec in v_vectors:
            arr = Arrow(start=vec.get_right(), end=result_vector.get_left(), buff=0.1, color=GREY)
            arrows.add(arr)
        self.play(
            FadeIn(arrows),
            run_time=1
        )
        self.play(
            ReplacementTransform(v_vectors.copy(), result_vector),
            Write(result_label),
            run_time=2
        )
        # Final clean up / hold
        self.wait(1.28)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 11.78
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
