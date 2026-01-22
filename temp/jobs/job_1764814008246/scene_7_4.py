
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
        # Setup data for the matrix
        # Raw scores (logits)
        raw_values = [
            ["2.0", "1.0", "0.5"],
            ["1.0", "3.0", "1.0"],
            ["0.2", "1.0", "2.5"]
        ]
        # Softmax probabilities (approximate for visualization)
        # These sum to 1.0 per row
        soft_values_str = [
            ["0.65", "0.24", "0.11"],
            ["0.09", "0.82", "0.09"],
            ["0.08", "0.18", "0.74"]
        ]
        soft_values_float = [
            [0.65, 0.24, 0.11],
            [0.09, 0.82, 0.09],
            [0.08, 0.18, 0.74]
        ]
        # Grouping for the matrix
        matrix_group = VGroup()
        squares = VGroup()
        raw_texts = VGroup()
        soft_texts = VGroup()
        # Constants for layout
        cell_size = 1.5
        spacing = 0.2
        start_pos = LEFT * 3.5 + UP * 1.5
        # Create the Grid and Text Objects
        for i in range(3):
            row_squares = VGroup()
            row_raw = VGroup()
            row_soft = VGroup()
            for j in range(3):
                # Position
                pos = start_pos + DOWN * i * (cell_size + spacing) + RIGHT * j * (cell_size + spacing)
                # Cell Background
                sq = Square(side_length=cell_size)
                sq.set_stroke(WHITE, 2)
                sq.set_fill(BLACK, opacity=1)
                sq.move_to(pos)
                row_squares.add(sq)
                # Raw Text
                rt = Text(raw_values[i][j], font_size=36, color=WHITE)
                rt.move_to(pos)
                row_raw.add(rt)
                # Softmax Text (Target)
                st = Text(soft_values_str[i][j], font_size=36)
                st.move_to(pos)
                # Color logic for softmax text/cell
                val = soft_values_float[i][j]
                if val > 0.6:
                    st.set_color(BLACK) # Dark text on bright bg
                else:
                    st.set_color(WHITE)
                row_soft.add(st)
            squares.add(row_squares)
            raw_texts.add(row_raw)
            soft_texts.add(row_soft)
        matrix_group.add(squares, raw_texts)
        # Labels
        label_raw = Text("Scaled Scores", font_size=24, color=BLUE).next_to(squares, UP)
        label_soft = Text("Softmax Probabilities", font_size=24, color=YELLOW).next_to(squares, UP)
        # 1. Visualization: Show Raw Matrix
        self.play(
            FadeIn(squares),
            Write(raw_texts),
            FadeIn(label_raw),
            run_time=2
        )
        self.wait(1)
        # 2. Transformation: Apply Softmax
        # Change colors of squares based on probability intensity
        target_squares = squares.copy()
        for i in range(3):
            for j in range(3):
                val = soft_values_float[i][j]
                # Interpolate color: Low=GREY, High=YELLOW/GREEN
                if val > 0.6:
                    target_squares[i][j].set_fill(YELLOW, opacity=0.8)
                    target_squares[i][j].set_stroke(YELLOW, opacity=1)
                elif val > 0.2:
                    target_squares[i][j].set_fill(BLUE, opacity=0.5)
                    target_squares[i][j].set_stroke(BLUE, opacity=1)
                else:
                    target_squares[i][j].set_fill(GREY, opacity=0.2)
                    target_squares[i][j].set_stroke(GREY, opacity=1)
        self.play(
            Transform(squares, target_squares),
            ReplacementTransform(raw_texts, soft_texts),
            ReplacementTransform(label_raw, label_soft),
            run_time=2.5
        )
        # 3. Bar Charts Visualization
        # Create bars to the right of each row
        bars_group = VGroup()
        sum_labels = VGroup()
        for i in range(3):
            # Base line for the row
            row_center = squares[i].get_center()
            base_start = row_center + RIGHT * 3
            base_end = base_start + RIGHT * 3
            axis = Line(base_start, base_end, color=WHITE)
            row_bars = VGroup()
            # Create 3 bars per row
            for j in range(3):
                val = soft_values_float[i][j]
                bar_height = val * 1.5 # Scale factor
                bar_width = 0.6
                bar = Rectangle(width=bar_width, height=bar_height)
                bar.set_stroke(WHITE, 1)
                # Color matching the matrix cells
                if val > 0.6:
                    bar.set_fill(YELLOW, 0.8)
                elif val > 0.2:
                    bar.set_fill(BLUE, 0.5)
                else:
                    bar.set_fill(GREY, 0.2)
                # Position bar: aligned to bottom on axis
                bar_x = base_start[0] + 0.5 + j * 1.0
                bar.move_to([bar_x, row_center[1] - 0.75 + bar_height/2, 0]) 
                # Note: -0.75 is roughly half square size to align with bottom of row
                row_bars.add(bar)
            sum_text = Text("Σ = 1.0", font_size=20, color=GREEN)
            sum_text.next_to(axis, RIGHT, buff=0.2)
            bars_group.add(VGroup(axis, row_bars))
            sum_labels.add(sum_text)
        # Animate Bars Growing
        self.play(
            Create(bars_group),
            run_time=2
        )
        self.play(
            Write(sum_labels),
            run_time=1.5
        )
        # 4. Highlight Focus
        # Highlight the highest probability in the grid and the corresponding bar
        highlights = VGroup()
        for i in range(3):
            # Find max index
            row_vals = soft_values_float[i]
            max_val = max(row_vals)
            max_idx = row_vals.index(max_val)
            # Highlight rect around cell
            high_rect = SurroundingRectangle(squares[i][max_idx], color=RED, buff=0.05)
            highlights.add(high_rect)
        self.play(
            Create(highlights),
            run_time=1.5
        )
        self.wait(1.5)
        # Cleanup for smooth exit (optional but good practice)
        self.play(
            FadeOut(Group(squares, soft_texts, label_soft, bars_group, sum_labels, highlights)),
            run_time=1
        )
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 12.068
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
