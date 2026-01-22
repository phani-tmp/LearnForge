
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
        # Scene: SLO 1: Introduction to Transformer Efficiency and Losses - Part 1
        # Narration: "Standard Transformers are incredibly powerful, but they come with a heavy cost. As the length of the input sequence grows, the computational resources required skyrocket, creating a quadratic bottleneck."
        # Helper function to create a grid of squares representing the attention matrix
        def create_attention_grid(n, size_side, base_color):
            squares = VGroup()
            # Create n*n squares
            for _ in range(n * n):
                sq = Square(side_length=1)
                sq.set_stroke(WHITE, width=1)
                sq.set_fill(base_color, opacity=0.6)
                squares.add(sq)
            # Arrange in a grid
            squares.arrange_in_grid(rows=n, cols=n, buff=0)
            # Resize the whole group to fit the visual area
            squares.width = size_side
            squares.height = size_side
            return squares
        # 1. Setup Input Tokens (Top of screen)
        # Represents the sequence length N
        token_box_size = 0.6
        token_group = VGroup()
        labels = ["A", "B", "C", "D"]
        for label in labels:
            box = Square(side_length=token_box_size, color=BLUE)
            txt = Text(label, font_size=24)
            token = VGroup(box, txt)
            token_group.add(token)
        token_group.arrange(RIGHT, buff=0.2)
        token_group.to_edge(UP, buff=1.0)
        # 2. Setup Grids (Center of screen)
        # Small Grid (4x4) - Low cost
        grid_size = 4.5
        grid_small = create_attention_grid(4, grid_size, GREEN)
        grid_small.next_to(token_group, DOWN, buff=0.5)
        # Medium Grid (8x8) - Medium cost
        grid_med = create_attention_grid(8, grid_size, YELLOW)
        grid_med.next_to(token_group, DOWN, buff=0.5)
        # Large Grid (16x16) - High cost
        grid_large = create_attention_grid(16, grid_size, RED)
        grid_large.next_to(token_group, DOWN, buff=0.5)
        # 3. Complexity Label
        complexity_label = Text("Cost: O(N²)", font_size=48, color=RED)
        complexity_label.next_to(grid_large, DOWN, buff=0.5)
        # --- ANIMATION SEQUENCE ---
        # Narration: "Standard Transformers are incredibly powerful..."
        # Action: Show initial tokens appearing
        self.play(
            FadeIn(token_group, shift=DOWN, lag_ratio=0.2),
            run_time=2.0
        )
        # Narration: "...but they come with a heavy cost."
        # Action: Show the initial interaction grid (Green)
        self.play(
            Create(grid_small),
            run_time=2.0
        )
        # Narration: "As the length of the input sequence grows..."
        # Action: Add more tokens to the input sequence
        new_tokens = VGroup()
        extra_labels = ["E", "F", "G", "H"]
        for label in extra_labels:
            box = Square(side_length=token_box_size, color=BLUE)
            txt = Text(label, font_size=24)
            token = VGroup(box, txt)
            new_tokens.add(token)
        # Group existing and new tokens to arrange them
        full_token_row = VGroup(*token_group, *new_tokens)
        full_token_row.arrange(RIGHT, buff=0.2)
        full_token_row.to_edge(UP, buff=1.0)
        # Animate the expansion of tokens and the grid becoming denser (Yellow)
        self.play(
            Transform(token_group, VGroup(*full_token_row[:4])), # Keep old ones in place relative to new arrangement
            FadeIn(new_tokens, shift=LEFT),
            ReplacementTransform(grid_small, grid_med),
            run_time=3.0
        )
        # Narration: "...the computational resources required skyrocket..."
        # Action: Tokens expand further (implied by dots) and grid becomes very dense/Red
        dots = Text("...", font_size=36)
        dots.next_to(full_token_row, RIGHT, buff=0.2)
        self.play(
            Write(dots),
            ReplacementTransform(grid_med, grid_large),
            run_time=3.0
        )
        # Narration: "...creating a quadratic bottleneck."
        # Action: Highlight the red grid and show the O(N^2) text
        self.play(
            grid_large.animate.set_fill(RED, opacity=0.8),
            Write(complexity_label),
            run_time=2.0
        )
        # Final brief pause to absorb the visual
        self.wait(1.3)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 13.316
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
