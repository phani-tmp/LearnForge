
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
        # Grid configuration
        grid_size = 5
        cell_size = 1.0
        grid_group = VGroup()
        upper_tri_group = VGroup()
        diagonal_group = VGroup()
        lower_tri_group = VGroup()
        # Create the grid cells
        for r in range(grid_size):
            for c in range(grid_size):
                # Create square
                sq = Square(side_length=cell_size)
                sq.set_stroke(WHITE, 2)
                sq.set_fill(BLACK, 0) # Initially transparent
                # Position square (centered)
                # Calculate offset to center the 5x5 grid
                x_pos = (c - (grid_size - 1) / 2) * cell_size
                y_pos = ((grid_size - 1) / 2 - r) * cell_size
                sq.move_to([x_pos, y_pos, 0])
                # Categorize cells
                if c > r:
                    upper_tri_group.add(sq)
                elif c == r:
                    diagonal_group.add(sq)
                else:
                    lower_tri_group.add(sq)
                grid_group.add(sq)
        # Labels
        title_text = Text("Attention Scores (Pre-Softmax)", font_size=36)
        title_text.next_to(grid_group, UP, buff=0.5)
        future_label = Text("Future Positions (Masked)", font_size=24, color=RED)
        future_label.next_to(grid_group, RIGHT, buff=1.0)
        future_arrow = Arrow(start=future_label.get_left(), end=upper_tri_group.get_center(), color=RED)
        # 1. Setup Scene (Sync: "We implement this restriction...")
        # Animate grid creation cleanly
        self.play(
            Create(grid_group),
            Write(title_text),
            run_time=3.0
        )
        # 2. Highlight Diagonal (Sync: "...take the attention score matrix...")
        # Emphasize the boundary line
        self.play(
            diagonal_group.animate.set_fill(TEAL, opacity=0.5).set_stroke(TEAL_A, 4),
            run_time=2.5
        )
        self.wait(0.5)
        # 3. Mask Upper Triangle (Sync: "...and target the upper triangular portion.")
        # Turn the upper triangle RED to show blocking/masking
        self.play(
            upper_tri_group.animate.set_fill(RED, opacity=0.6).set_stroke(RED_E, 2),
            FadeIn(future_label),
            GrowArrow(future_arrow),
            run_time=3.5
        )
        # 4. Final Emphasis (Sync: End of thought)
        # Flash the masked area to ensure focus is on what is being removed/hidden
        self.play(
            Indicate(upper_tri_group, color=RED_A, scale_factor=1.05),
            run_time=1.5
        )
        self.wait(1.38)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 12.38
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
