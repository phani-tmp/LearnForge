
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
        # Scene: Preserving Autoregression: Masked Self-Attention Part 5
        # Duration: ~14.6 seconds
        # 1. Setup Objects
        # Create the Softmax Function Block
        softmax_box = Rectangle(height=2, width=3, color=BLUE, fill_opacity=0.2)
        softmax_label = Text("Softmax", font_size=36, color=BLUE).move_to(softmax_box.center())
        softmax_group = VGroup(softmax_box, softmax_label)
        # Create Input Matrix (Scores with -inf)
        # 3x3 Grid for clarity
        # [ 2.0, -inf, -inf ]
        # [ 1.5,  2.5, -inf ]
        # [ 0.5,  1.0,  3.0 ]
        grid_size = 0.8
        input_vals = [
            ["2.0", "-inf", "-inf"],
            ["1.5", "2.5", "-inf"],
            ["0.5", "1.0", "3.0"]
        ]
        input_cells = VGroup()
        input_texts = VGroup()
        for i in range(3):
            for j in range(3):
                square = Square(side_length=grid_size, color=WHITE, stroke_width=2)
                square.move_to(np.array([j * grid_size, -i * grid_size, 0]))
                val_str = input_vals[i][j]
                color = RED if val_str == "-inf" else WHITE
                text = Text(val_str, font_size=20, color=color, font="Monospace")
                text.move_to(square.center())
                input_cells.add(square)
                input_texts.add(text)
        input_matrix = VGroup(input_cells, input_texts).arrange_in_grid(rows=3, buff=0)
        input_matrix.next_to(softmax_box, LEFT, buff=2)
        # Create Output Matrix (Probabilities with 0.0)
        # [ 1.0,  0.0,  0.0 ]
        # [ 0.3,  0.7,  0.0 ]
        # [ 0.1,  0.2,  0.7 ]
        output_vals = [
            ["1.0", "0.0", "0.0"],
            ["0.3", "0.7", "0.0"],
            ["0.1", "0.2", "0.7"]
        ]
        output_cells = VGroup()
        output_texts = VGroup()
        zeros_to_highlight = VGroup() # Group for the 0.0s
        for i in range(3):
            for j in range(3):
                square = Square(side_length=grid_size, color=TEAL, stroke_width=2)
                square.move_to(np.array([j * grid_size, -i * grid_size, 0]))
                val_str = output_vals[i][j]
                # Highlight the zeros that were previously -inf
                is_masked_zero = (i == 0 and j > 0) or (i == 1 and j > 1)
                color = YELLOW if is_masked_zero else TEAL
                text = Text(val_str, font_size=20, color=color, font="Monospace")
                text.move_to(square.center())
                output_cells.add(square)
                output_texts.add(text)
                if is_masked_zero:
                    zeros_to_highlight.add(text)
        output_matrix = VGroup(output_cells, output_texts).arrange_in_grid(rows=3, buff=0)
        output_matrix.move_to(input_matrix.get_center()) # Start at input position for transform
        # Token Visualization (Bottom of screen)
        # Tokens: T1, T2, T3, T4
        tokens = VGroup()
        for k in range(4):
            t = Circle(radius=0.4, color=WHITE, fill_opacity=0.1)
            label = Text(f"T{k+1}", font_size=24)
            t_group = VGroup(t, label)
            tokens.add(t_group)
        tokens.arrange(RIGHT, buff=1.0)
        tokens.to_edge(DOWN, buff=1.0)
        # Rays from T3
        # Ray back to T1
        ray_1 = Arrow(start=tokens[2].get_top(), end=tokens[0].get_top(), color=GREEN, buff=0.1, path_arc=0.5)
        # Ray back to T2
        ray_2 = Arrow(start=tokens[2].get_top(), end=tokens[1].get_top(), color=GREEN, buff=0.1, path_arc=0.3)
        # Ray forward to T4 (Blocked)
        ray_4_base = Line(start=tokens[2].get_right(), end=tokens[3].get_left(), color=RED)
        ray_4_cross = Text("X", color=RED, font_size=30).move_to(ray_4_base.get_center())
        ray_4_label = Text("0.0", color=YELLOW, font_size=20).next_to(ray_4_cross, UP, buff=0.1)
        ray_group = VGroup(ray_1, ray_2, ray_4_base, ray_4_cross, ray_4_label)
        # 2. Animation Sequence
        # Phase 1: Show Input and Softmax (0s - 3s)
        self.play(
            FadeIn(input_matrix, shift=RIGHT),
            Create(softmax_group),
            run_time=2
        )
        self.wait(1)
        # Phase 2: Pass through Softmax (3s - 7s)
        # Animate input moving into box and output moving out
        self.play(
            input_matrix.animate.move_to(softmax_box.get_center()).set_opacity(0),
            run_time=1.5
        )
        output_matrix.move_to(softmax_box.get_center())
        self.play(
            output_matrix.animate.next_to(softmax_box, RIGHT, buff=2),
            run_time=1.5
        )
        # Phase 3: Highlight the Transformation (7s - 10s)
        # Flash the zeros that came from -inf
        self.play(
            Indicate(zeros_to_highlight, color=RED, scale_factor=1.5),
            run_time=2
        )
        self.wait(1)
        # Phase 4: Token Visualization (10s - 14.6s)
        # Fade out matrices to clear space, show tokens
        self.play(
            FadeOut(input_matrix),
            FadeOut(softmax_group),
            output_matrix.animate.scale(0.7).to_edge(UL),
            FadeIn(tokens, shift=UP),
            run_time=1.5
        )
        # Show attention rays from T3
        # T3 attends to T1 and T2 (Green), but T4 is blocked (Red/Zero)
        self.play(
            Create(ray_1),
            Create(ray_2),
            run_time=1.5
        )
        self.play(
            Create(ray_4_base),
            Write(ray_4_cross),
            Write(ray_4_label),
            run_time=1.5
        )
        self.wait(0.6) # Pad to ~14.6s
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 14.612
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
