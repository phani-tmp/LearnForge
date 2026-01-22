
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("SLO 12: The Decoder's Unique S", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # INNER LOGIC ONLY
        # Setup data
        rows = 5
        cols = 5
        cell_size = 1.2
        # Raw attention scores (arbitrary values for demonstration)
        raw_values = [
            [2.5, 0.1, -0.5, 1.2, 0.8],
            [0.2, 3.0, 0.5, -1.0, 1.5],
            [1.1, 0.9, 2.8, 1.5, -0.2],  # Target Row (3rd token)
            [-0.5, 1.2, 0.3, 3.1, 0.4],
            [0.8, -0.2, 1.0, 0.5, 2.9]
        ]
        # Create Grid of Squares
        grid_squares = VGroup()
        raw_text_group = VGroup()
        masked_text_group = VGroup()
        softmax_text_group = VGroup()
        # Position grid centered
        start_x = - (cols * cell_size) / 2 + cell_size / 2
        start_y = (rows * cell_size) / 2 - cell_size / 2
        # Helper to calculate Softmax for a list, ignoring -inf
        def get_softmax_row(row_vals, row_idx):
            # Filter for auto-regressive property (only cols <= row_idx)
            valid_exps = []
            for c_idx, val in enumerate(row_vals):
                if c_idx <= row_idx:
                    valid_exps.append(np.exp(val))
                else:
                    valid_exps.append(0) # Treat as 0 for sum calculation effectively
            total = sum(valid_exps)
            probs = []
            for c_idx in range(len(row_vals)):
                if c_idx <= row_idx:
                    probs.append(valid_exps[c_idx] / total)
                else:
                    probs.append(0.0)
            return probs
        # Build the visual objects
        for r in range(rows):
            for c in range(cols):
                # 1. The Square Container
                sq = Square(side_length=cell_size)
                sq.set_stroke(color=BLUE, width=2)
                sq.set_fill(color=BLACK, opacity=1)
                pos = np.array([start_x + c * cell_size, start_y - r * cell_size, 0])
                sq.move_to(pos)
                grid_squares.add(sq)
                # 2. Raw Value Text
                val = raw_values[r][c]
                t_raw = Text(f"{val:.1f}", font="Arial", weight=BOLD).scale(0.5)
                t_raw.move_to(pos)
                t_raw.set_color(TEAL)
                raw_text_group.add(t_raw)
                # 3. Masked Value Text (Upper Triangle becomes -inf)
                if c > r:
                    t_mask = Text("-inf", font="Arial", weight=BOLD).scale(0.5)
                    t_mask.set_color(RED)
                else:
                    t_mask = Text(f"{val:.1f}", font="Arial", weight=BOLD).scale(0.5)
                    t_mask.set_color(TEAL)
                t_mask.move_to(pos)
                masked_text_group.add(t_mask)
                # 4. Softmax Value Text
                probs = get_softmax_row(raw_values[r], r)
                prob = probs[c]
                if prob == 0.0:
                    t_soft = Text("0.00", font="Arial").scale(0.5)
                    t_soft.set_color(GREY)
                else:
                    t_soft = Text(f"{prob:.2f}", font="Arial", weight=BOLD).scale(0.5)
                    t_soft.set_color(YELLOW)
                t_soft.move_to(pos)
                softmax_text_group.add(t_soft)
        # Center the whole grid
        full_group = VGroup(grid_squares, raw_text_group, masked_text_group, softmax_text_group)
        full_group.move_to(ORIGIN)
        # Labels
        label_raw = Text("Raw Scores", font="Arial").scale(0.7).next_to(grid_squares, UP)
        label_mask = Text("Masking", font="Arial").scale(0.7).next_to(grid_squares, UP)
        label_soft = Text("Softmax", font="Arial").scale(0.7).next_to(grid_squares, UP)
        # --- ANIMATION SEQUENCE ---
        # 1. Setup (2s)
        self.play(
            Create(grid_squares),
            Write(raw_text_group),
            Write(label_raw),
            run_time=2
        )
        # 2. Apply Mask (3s)
        # Identify upper triangle indices for visual emphasis
        upper_triangle_indices = [i for i, (r, c) in enumerate([(r, c) for r in range(rows) for c in range(cols)]) if c > r]
        mask_animations = []
        # Prepare transform: Raw -> Masked
        self.play(
            Transform(label_raw, label_mask),
            Transform(raw_text_group, masked_text_group),
            run_time=2
        )
        self.wait(1)
        # 3. Apply Softmax (4s)
        # Visual transition to probabilities
        self.play(
            Transform(label_raw, label_soft),
            Transform(raw_text_group, softmax_text_group),
            run_time=3
        )
        self.wait(1)
        # 4. Focus on 3rd Token (Row index 2) (5.376s)
        # Highlight Row 2
        row_idx = 2 # 3rd token
        start_index = row_idx * cols
        row_squares = VGroup(*[grid_squares[i] for i in range(start_index, start_index + cols)])
        row_texts = VGroup(*[raw_text_group[i] for i in range(start_index, start_index + cols)])
        # Create a rectangle to highlight the 3rd row
        highlight_rect = Rectangle(width=cols*cell_size + 0.2, height=cell_size + 0.2)
        highlight_rect.move_to(row_squares.get_center())
        highlight_rect.set_stroke(color=YELLOW, width=4)
        highlight_rect.set_fill(opacity=0)
        # Arrows indicating the split
        # Allowed: indices 0, 1, 2. Forbidden: 3, 4.
        arrow_allowed = Arrow(start=LEFT, end=RIGHT, color=GREEN).scale(0.5)
        arrow_allowed.next_to(row_squares[0], LEFT)
        label_attend = Text("Attends", font="Arial", color=GREEN).scale(0.4).next_to(arrow_allowed, UP, buff=0.1)
        arrow_forbidden = Arrow(start=UP, end=DOWN, color=RED).scale(0.5)
        arrow_forbidden.next_to(row_squares[3], UP)
        label_ignore = Text("Ignores", font="Arial", color=RED).scale(0.4).next_to(arrow_forbidden, UP, buff=0.1)
        # Animate Highlighting
        self.play(
            Create(highlight_rect),
            self.camera.frame.animate.scale(0.8).move_to(highlight_rect),
            run_time=2
        )
        self.play(
            FadeIn(arrow_allowed), FadeIn(label_attend),
            FadeIn(arrow_forbidden), FadeIn(label_ignore),
            row_squares[3].animate.set_fill(RED, opacity=0.3),
            row_squares[4].animate.set_fill(RED, opacity=0.3),
            row_squares[0].animate.set_fill(GREEN, opacity=0.3),
            row_squares[1].animate.set_fill(GREEN, opacity=0.3),
            row_squares[2].animate.set_fill(GREEN, opacity=0.3),
            run_time=2.376
        )
        self.wait(1)
        
        # Dynamic Duration Hold
        # We wait for the specific audio duration passed by the engine
        self.wait(15.376)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
