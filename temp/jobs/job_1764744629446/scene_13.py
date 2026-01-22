
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("SLO 13: Masked Multi-Head Atte", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Scene: Masked Multi-Head Attention: Preventing Future Information Leakage
        # Time estimate: ~13.5 seconds
        # 1. Setup the Matrix Grid parameters (4x4 representing 4 tokens)
        grid_size = 4
        square_size = 1.2
        padding = 0.1
        start_color = BLUE
        leak_color = RED
        masked_color = BLACK # Represents -inf score / 0 probability
        valid_color = TEAL
        # Create the VGroup for the matrix
        matrix_group = VGroup()
        squares = [] # To store individual square objects for animation access
        # Generate the 4x4 Grid
        for i in range(grid_size):
            row_squares = []
            for j in range(grid_size):
                # Create square representing attention score
                sq = Square(side_length=square_size)
                sq.set_fill(start_color, opacity=0.3)
                sq.set_stroke(WHITE, 1)
                # Position: j is x (col), i is y (row, negative to go down)
                sq.move_to(np.array([j * (square_size + padding), -i * (square_size + padding), 0]))
                matrix_group.add(sq)
                row_squares.append(sq)
            squares.append(row_squares)
        matrix_group.center()
        # 2. Add Labels (Tokens T1 to T4)
        labels = VGroup()
        for i in range(grid_size):
            # Row labels (Queries - Current Position)
            row_label = Text(f"T{i+1}", font_size=24, color=WHITE)
            row_label.next_to(squares[i][0], LEFT, buff=0.5)
            labels.add(row_label)
            # Column labels (Keys - Context)
            col_label = Text(f"T{i+1}", font_size=24, color=WHITE)
            col_label.next_to(squares[0][i], UP, buff=0.5)
            labels.add(col_label)
        # Scene Title
        title = Text("Attention Scores", font_size=36)
        title.to_edge(UP)
        # 3. Animation Sequence
        # [0.0s - 2.0s] Phase 1: Show full attention matrix
        self.play(
            Write(title),
            Create(matrix_group),
            FadeIn(labels),
            run_time=2
        )
        # [2.0s - 5.0s] Phase 2: Identify the problem (Future Leakage)
        # Identify upper triangular part (where column index > row index)
        upper_tri_group = VGroup()
        for i in range(grid_size):
            for j in range(grid_size):
                if j > i:
                    upper_tri_group.add(squares[i][j])
        leakage_text = Text("Future Leakage!", font_size=32, color=leak_color)
        leakage_text.next_to(matrix_group, DOWN, buff=0.5)
        # Highlight the future tokens in RED (Danger)
        self.play(
            upper_tri_group.animate.set_fill(leak_color, opacity=0.8),
            FadeIn(leakage_text),
            run_time=1.5
        )
        self.wait(1.5)
        # [5.0s - 9.0s] Phase 3: Apply Mask
        # Transform explanation text
        mask_text = Text("Apply Mask (-inf)", font_size=32, color=YELLOW)
        mask_text.move_to(leakage_text.get_center())
        self.play(
            ReplacementTransform(leakage_text, mask_text),
            run_time=1
        )
        # Create "0" text for zero probability after softmax
        zeros_group = VGroup()
        for i in range(grid_size):
            for j in range(grid_size):
                if j > i:
                    z = Text("0", font_size=30, color=GRAY)
                    z.move_to(squares[i][j].get_center())
                    zeros_group.add(z)
        # Turn upper triangle BLACK (Masked out) and show 0s
        self.play(
            upper_tri_group.animate.set_fill(masked_color, opacity=1).set_stroke(GRAY, 0.2),
            FadeIn(zeros_group),
            run_time=2
        )
        self.wait(1)
        # [9.0s - 13.5s] Phase 4: Final Valid Causal State
        final_text = Text("Causal Attention", font_size=32, color=valid_color)
        final_text.move_to(mask_text.get_center())
        # Identify lower triangle (Valid connections)
        lower_tri_group = VGroup()
        for i in range(grid_size):
            for j in range(grid_size):
                if j <= i:
                    lower_tri_group.add(squares[i][j])
        # Highlight valid connections in TEAL
        self.play(
            ReplacementTransform(mask_text, final_text),
            lower_tri_group.animate.set_fill(valid_color, opacity=0.8),
            run_time=1.5
        )
        # Hold final state
        self.wait(3)
        
        # Dynamic Duration Hold
        # We wait for the specific audio duration passed by the engine
        self.wait(13.504)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
