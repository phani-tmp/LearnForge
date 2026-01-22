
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
        header = Text("SLO 2: Introduction to the Tra", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Create the text labels (No Text allowed)
        rnn_label = Text("Sequential Processing (RNN)", font_size=36, color=BLUE).to_edge(UP)
        transformer_label = Text("Parallel Processing (Transformer)", font_size=36, color=YELLOW).to_edge(UP)
        # --- PART 1: THE RNN (SEQUENTIAL) ---
        # Create 5 horizontal arrows representing vectors in a chain
        rnn_vectors = VGroup()
        for i in range(5):
            # Using Arrow to represent vector flow
            arrow = Arrow(start=LEFT, end=RIGHT, buff=0, color=BLUE_E, stroke_width=4)
            arrow.set_length(1.5)
            rnn_vectors.add(arrow)
        # Arrange them horizontally
        rnn_vectors.arrange(RIGHT, buff=0.2)
        rnn_vectors.move_to(ORIGIN)
        # Animation: Sequential processing
        # Total time so far: 0s
        self.add(rnn_label)
        self.wait(0.5)
        # Light up arrows sequentially (0.5s each = 2.5s total)
        for i, arrow in enumerate(rnn_vectors):
            self.play(
                arrow.animate.set_color(BLUE_A).set_stroke(width=8),
                run_time=0.4
            )
            # Reset previous slightly to show passing of state
            if i > 0:
                rnn_vectors[i-1].set_color(BLUE).set_stroke(width=4)
        self.wait(0.5)
        # Total time: ~3.5s
        # --- PART 2: SNAP TO MATRIX ---
        # Create the Matrix visualization (5 rows, stacked)
        # Representing 5x64 embedding matrix
        matrix_group = VGroup()
        for i in range(5):
            # Each row is a long rectangle
            row = Rectangle(width=5, height=0.6, color=TEAL, fill_opacity=0.5, fill_color=TEAL_E)
            matrix_group.add(row)
        matrix_group.arrange(DOWN, buff=0.1)
        matrix_group.move_to(ORIGIN)
        # Transformation: RNN Chain -> Transformer Matrix
        # Rotate arrows 90 degrees and morph into rectangles
        self.play(
            ReplacementTransform(rnn_label, transformer_label),
            ReplacementTransform(rnn_vectors, matrix_group),
            run_time=1.5
        )
        # Total time: ~5.0s
        # --- PART 3: THE ATTENTION WEB (PARALLEL) ---
        # Shift matrix to the left to make room for heatmap
        self.play(
            matrix_group.animate.shift(LEFT * 3),
            run_time=1.0
        )
        # Create Bezier curves connecting every row to every other row
        connections = VGroup()
        for i in range(5):
            start_row = matrix_group[i]
            start_point = start_row.get_right()
            for j in range(5):
                end_row = matrix_group[j]
                end_point = end_row.get_right()
                # Create a curve that loops out and back
                # Control points determine the "arc" of the attention
                p1 = start_point + RIGHT * 2 + UP * (i - 2) * 0.5
                p2 = end_point + RIGHT * 2 + UP * (j - 2) * 0.5
                curve = CubicBezier(
                    start_point, 
                    p1, 
                    p2, 
                    end_point,
                    color=GOLD,
                    stroke_opacity=0.3,
                    stroke_width=2
                )
                connections.add(curve)
        # Animate ALL connections appearing simultaneously (Parallelism)
        self.play(
            Create(connections),
            run_time=2.5,
            rate_func=smooth
        )
        # Pulse the connections to emphasize active attention
        self.play(
            connections.animate.set_stroke(opacity=0.8, width=3).set_color(YELLOW),
            run_time=0.8
        )
        self.play(
            connections.animate.set_stroke(opacity=0.3, width=2).set_color(GOLD),
            run_time=0.8
        )
        # Total time: ~10.1s
        # --- PART 4: THE HEATMAP GRID ---
        # Create a 5x5 Grid to represent the Attention Map
        grid_squares = VGroup()
        for i in range(5):
            for j in range(5):
                sq = Square(side_length=0.6)
                sq.set_stroke(color=WHITE, width=1)
                sq.set_fill(color=BLACK, opacity=1)
                grid_squares.add(sq)
        grid_squares.arrange_in_grid(rows=5, cols=5, buff=0)
        grid_squares.move_to(RIGHT * 3.5)
        # Transform the chaotic web into the structured grid
        self.play(
            ReplacementTransform(connections, grid_squares),
            run_time=2.0
        )
        # Highlight specific relationships (Diagonal + some distant words)
        # This simulates the model "attending" to specific tokens
        highlights = [
            0, 6, 12, 18, 24, # Diagonal (Self)
            3, 15, 22         # Random "distant" relationships
        ]
        highlight_anims = []
        for index in highlights:
            sq = grid_squares[index]
            # Bright yellow for strong attention
            highlight_anims.append(sq.animate.set_fill(color=YELLOW, opacity=1))
        # Fill the rest with low attention (dark purple/black)
        for i in range(25):
            if i not in highlights:
                highlight_anims.append(grid_squares[i].animate.set_fill(color=PURPLE_E, opacity=0.5))
        self.play(*highlight_anims, run_time=1.5)
        # Add label for the grid
        heatmap_label = Text("Attention Map", font_size=24, color=WHITE).next_to(grid_squares, UP)
        self.play(Write(heatmap_label), run_time=1.0)
        # Final Zoom out slightly to see the whole architecture
        self.play(
            self.camera.frame.animate.scale(1.1),
            run_time=2.0
        )
        # Final pause to fill exact duration
        self.wait(1.728)
        
        # Dynamic Duration Hold
        # We wait for the specific audio duration passed by the engine
        self.wait(18.328)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
