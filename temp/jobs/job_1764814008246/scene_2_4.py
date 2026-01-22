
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
        # 1. Setup Data
        sentence = "The animal didn't cross the street because it was too tired."
        word_list = sentence.split(" ")
        # Indices for "it", "animal", "tired."
        idx_it = 7
        idx_animal = 1
        idx_tired = 10
        # 2. Initial Visualization: Linear Sentence
        # Create Text objects for each word
        words_inline = VGroup(*[Text(w, font_size=32) for w in word_list])
        words_inline.arrange(RIGHT, buff=0.15)
        # Position slightly down from top to allow space for arcs
        words_inline.to_edge(UP, buff=2.5)
        # 3. Attention Lines (Arcs)
        # Define start and end points
        p_it = words_inline[idx_it].get_top()
        p_animal = words_inline[idx_animal].get_top()
        p_tired = words_inline[idx_tired].get_top()
        # Arc "it" -> "animal" (Right to Left)
        # angle=-PI/2 makes a Right-to-Left arrow curve UP
        arc_animal = CurvedArrow(p_it, p_animal, angle=-PI/2, color=YELLOW, stroke_width=4)
        # Arc "it" -> "tired." (Left to Right)
        # angle=PI/2 makes a Left-to-Right arrow curve UP
        arc_tired = CurvedArrow(p_it, p_tired, angle=PI/2, color=YELLOW, stroke_width=4)
        arcs = VGroup(arc_animal, arc_tired)
        # 4. Matrix Visualization Setup
        rows = len(word_list)
        cols = len(word_list)
        cell_side = 0.45
        # Create the grid structure (initially invisible or dark)
        grid = VGroup()
        squares_group = VGroup() # Flat list for animation
        for r in range(rows):
            row_group = VGroup()
            for c in range(cols):
                sq = Square(side_length=cell_side)
                sq.set_stroke(GREY, width=1, opacity=0.5)
                sq.set_fill(BLACK, opacity=1)
                # Position relative to origin, will move later
                sq.move_to(RIGHT * (c * cell_side) + DOWN * (r * cell_side))
                row_group.add(sq)
                squares_group.add(sq)
            grid.add(row_group)
        # Center the grid and move it down
        grid.move_to(ORIGIN)
        grid.to_edge(DOWN, buff=0.5)
        # Labels for Matrix
        # Row labels (Vertical list on the left)
        row_labels = VGroup()
        for i, w in enumerate(word_list):
            label = Text(w, font_size=20)
            label.next_to(grid[i][0], LEFT, buff=0.2)
            row_labels.add(label)
        # Column labels (Horizontal list on top, rotated)
        col_labels = VGroup()
        for i, w in enumerate(word_list):
            label = Text(w, font_size=20)
            label.rotate(90 * DEGREES)
            label.next_to(grid[0][i], UP, buff=0.2)
            col_labels.add(label)
        # 5. Animation Sequence
        # [0.0s - 2.0s] Write Sentence
        self.play(Write(words_inline), run_time=2.0)
        # [2.0s - 4.5s] Show Attention Arcs & Highlight 'it'
        self.play(
            words_inline[idx_it].animate.set_color(YELLOW),
            Create(arcs),
            run_time=1.5
        )
        self.wait(1.0) 
        # [4.5s - 7.0s] Transform to Matrix
        # Fade out arcs, move words to row labels, fade in col labels and grid
        self.play(
            FadeOut(arcs),
            ReplacementTransform(words_inline, row_labels),
            FadeIn(col_labels),
            Create(squares_group),
            run_time=2.5
        )
        # [7.0s - 10.0s] Heatmap Activation
        # Animate the colors of the grid cells to show attention weights
        heatmap_anims = []
        for r in range(rows):
            for c in range(cols):
                target_color = BLUE_E # Base background
                opacity = 0.2
                # Highlight logic for the "it" row
                if r == idx_it:
                    if c == idx_animal:
                        target_color = YELLOW
                        opacity = 1.0
                    elif c == idx_tired:
                        target_color = YELLOW
                        opacity = 0.8
                    elif c == idx_it:
                        target_color = TEAL
                        opacity = 0.5
                    else:
                        target_color = BLUE
                        opacity = 0.3
                # Diagonal self-attention baseline
                elif r == c:
                    target_color = TEAL
                    opacity = 0.3
                cell = grid[r][c]
                heatmap_anims.append(cell.animate.set_fill(target_color, opacity=opacity))
        self.play(*heatmap_anims, run_time=3.0)
        # [10.0s - 13.4s] Highlight specific connections and Hold
        cell_animal = grid[idx_it][idx_animal]
        cell_tired = grid[idx_it][idx_tired]
        rect_animal = SurroundingRectangle(cell_animal, color=WHITE, buff=0, stroke_width=3)
        rect_tired = SurroundingRectangle(cell_tired, color=WHITE, buff=0, stroke_width=3)
        self.play(
            Create(rect_animal),
            Create(rect_tired),
            run_time=1.0
        )
        # Final wait to reach ~13.4s total
        self.wait(2.4)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 13.412
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
