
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
        # Scene: The Limitations of RNNs - Transition to Transformers
        # Duration: ~13.748 seconds
        # 1. SETUP: RNN Visuals (The "Before" state)
        # We create a chain of nodes to represent the sequential nature of RNNs.
        rnn_nodes = VGroup(*[
            Circle(radius=0.4, color=RED, fill_opacity=0.5)
            for _ in range(6)
        ]).arrange(RIGHT, buff=0.8)
        rnn_arrows = VGroup()
        for i in range(len(rnn_nodes) - 1):
            arrow = Arrow(
                start=rnn_nodes[i].get_right(),
                end=rnn_nodes[i+1].get_left(),
                buff=0.1,
                color=RED,
                max_tip_length_to_length_ratio=0.15
            )
            rnn_arrows.add(arrow)
        rnn_group = VGroup(rnn_nodes, rnn_arrows).move_to(ORIGIN)
        rnn_text = Text("Sequential Recurrence", font_size=36, color=RED).next_to(rnn_group, UP)
        # 2. SETUP: Transformer Visuals (The "After" state)
        # Input tokens at the bottom
        input_tokens = VGroup(*[
            Square(side_length=0.6, color=BLUE, fill_opacity=0.5)
            for _ in range(8)
        ]).arrange(RIGHT, buff=0.3).to_edge(DOWN, buff=1.0)
        # The Transformer Block (Main processing unit)
        transformer_block = Rectangle(
            height=3.5, width=8,
            color=GREEN,
            fill_color=GREEN,
            fill_opacity=0.2
        ).move_to(UP * 0.5)
        block_label = Text("Transformer Block", font_size=24, color=GREEN).next_to(transformer_block, UP)
        # Connection lines (Parallel processing)
        # Lines connect each token directly to the block above
        parallel_lines = VGroup()
        for token in input_tokens:
            line = Line(
                start=token.get_top(),
                end=[token.get_center()[0], transformer_block.get_bottom()[1], 0],
                color=YELLOW
            )
            parallel_lines.add(line)
        # Internal Grid (To represent matrix/parallel computation inside the block)
        grid = VGroup()
        rows = 4
        cols = 8
        x_start = transformer_block.get_left()[0]
        x_end = transformer_block.get_right()[0]
        y_start = transformer_block.get_top()[1]
        y_end = transformer_block.get_bottom()[1]
        step_x = (x_end - x_start) / cols
        step_y = (y_start - y_end) / rows
        for i in range(1, cols):
            x = x_start + i * step_x
            grid.add(Line([x, y_start, 0], [x, y_end, 0], color=GREEN, stroke_opacity=0.3))
        for i in range(1, rows):
            y = y_start - i * step_y
            grid.add(Line([x_start, y, 0], [x_end, y, 0], color=GREEN, stroke_opacity=0.3))
        transformer_group = VGroup(input_tokens, transformer_block, block_label, parallel_lines, grid)
        # ANIMATION SEQUENCE
        # Initial State: Show RNN
        self.add(rnn_group, rnn_text)
        self.wait(0.5)
        # Part 1: Dispensing with Recurrence (0.5s - 4.5s)
        # Narration: "To solve this, the Transformer architecture proposes dispensing with recurrence entirely."
        # Visual: The RNN chain shatters/dissolves.
        # FIX: Replaced 'ease_in_out_quart' with 'smooth' to resolve NameError
        self.play(
            FadeOut(rnn_text, scale=0.5),
            rnn_group.animate.arrange(UP, buff=2).set_opacity(0), # Scatter upwards
            run_time=2.5,
            rate_func=smooth
        )
        self.remove(rnn_group) # Ensure cleanup
        # Part 2: Introducing Structure (4.5s - 8.0s)
        # Narration: "By removing the sequential constraint..."
        # Visual: Fade in the structure of the Transformer (Inputs and Block).
        self.play(
            FadeIn(input_tokens, shift=UP),
            Create(transformer_block),
            Write(block_label),
            Create(grid),
            run_time=2.5
        )
        # Part 3: Massive Parallelization (8.0s - 11.0s)
        # Narration: "...it allows for massive parallelization..."
        # Visual: All lines from inputs shoot up to the block AT THE SAME TIME.
        # This contrasts with the sequential arrow-by-arrow movement of RNNs.
        # FIX: Replaced 'rush_into' with 'smooth' to ensure safety
        self.play(
            Create(parallel_lines, lag_ratio=0), # lag_ratio=0 ensures simultaneous creation
            input_tokens.animate.set_color(YELLOW), # Highlight inputs activating
            run_time=1.5,
            rate_func=smooth
        )
        # Part 4: Faster Training / Full Activation (11.0s - 13.7s)
        # Narration: "...and significantly faster training times."
        # Visual: The whole block lights up/flashes, indicating instant processing of the whole sequence.
        flash_rect = transformer_block.copy().set_fill(YELLOW, opacity=0.5).set_stroke(width=0)
        speed_text = Text("Parallel Processing", font_size=48, color=YELLOW).move_to(transformer_block.get_center())
        self.play(
            FadeIn(flash_rect, run_time=0.2),
            FadeOut(grid, run_time=0.2)
        )
        self.play(
            FadeOut(flash_rect, run_time=0.5),
            FadeIn(grid, run_time=0.5),
            Write(speed_text),
            run_time=1.0
        )
        # Hold for the final moment to fill time
        self.wait(1.2)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 13.748
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
