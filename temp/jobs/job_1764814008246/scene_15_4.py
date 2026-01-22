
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
        # SLO 15: Preserving Autoregression: Implementing Masked Self-Attention - Part 4
        # Initialize the matrix dimensions and cell size
        rows, cols = 4, 4
        cell_size = 1.2
        matrix_group = VGroup()
        squares = VGroup()
        original_texts = VGroup()
        upper_tri_squares = VGroup()
        upper_tri_texts = VGroup()
        inf_texts = VGroup()
        # Define dummy dot-product scores for a 4x4 matrix
        scores = [
            ["12", "5", "-2", "9"],
            ["8", "14", "3", "0"],
            ["-1", "6", "11", "4"],
            ["2", "7", "5", "15"]
        ]
        # Construct the grid
        for i in range(rows):
            for j in range(cols):
                # Create cell square
                square = Square(side_length=cell_size)
                square.set_stroke(BLUE, 2)
                square.set_fill(BLACK, opacity=0.0)
                # Position: Grid centered at ORIGIN initially
                # x: (j - (cols-1)/2) * size
                # y: ((rows-1)/2 - i) * size
                x_pos = (j - 1.5) * cell_size
                y_pos = (1.5 - i) * cell_size
                square.move_to(RIGHT * x_pos + UP * y_pos)
                # Create text score
                score_text = Text(scores[i][j], font_size=24, color=WHITE)
                score_text.move_to(square.get_center())
                # Add to main groups
                squares.add(square)
                original_texts.add(score_text)
                # Identify Upper Triangle (where column index > row index)
                if j > i:
                    upper_tri_squares.add(square)
                    upper_tri_texts.add(score_text)
                    # Create the replacement infinity symbol
                    # Using Text with a standard font usually supports the infinity symbol
                    inf_sym = Text("-∞", font_size=32, color=RED)
                    inf_sym.move_to(square.get_center())
                    inf_texts.add(inf_sym)
        matrix_group.add(squares, original_texts)
        # Center the matrix
        matrix_group.move_to(ORIGIN)
        # ANIMATION SEQUENCE
        # 1. Setup: Fade in the matrix (representing previous state)
        self.play(
            FadeIn(squares),
            Write(original_texts),
            run_time=1.5
        )
        # 2. Zoom in: Scale up the matrix to focus attention
        # We scale the entire group to make it larger and more distinct
        self.play(
            matrix_group.animate.scale(1.5),
            run_time=2.0
        )
        # 3. Visual Cue: Highlight the upper triangle cells
        # We change the fill color to indicate these cells are being targeted/masked
        self.play(
            upper_tri_squares.animate.set_fill(GREY, opacity=0.3),
            run_time=2.0
        )
        # 4. Action: Replace numerical values with Negative Infinity
        # "We fill this upper triangle with negative infinity."
        self.play(
            ReplacementTransform(upper_tri_texts, inf_texts),
            run_time=2.5
        )
        # 5. Hold and Explain
        # "By setting these scores to the lowest possible value..."
        # The lower triangle remains untouched with original scores.
        self.wait(3.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 11.492
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
