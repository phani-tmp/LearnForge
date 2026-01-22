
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
        header = Text("SLO 6: The Encoder Layer: Mult", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Setup main groups
        # 5 Vectors, representing the sequence
        # Each vector is composed of 4 segments (Heads)
        heads_colors = [BLUE, TEAL, GREEN, YELLOW]
        num_vectors = 5
        num_heads = 4
        # Create the initial vectors (Columns)
        vectors = VGroup()
        for i in range(num_vectors):
            column = VGroup()
            for j in range(num_heads):
                # Using Rectangle to represent vector segments
                segment = Rectangle(
                    width=0.6, 
                    height=0.6, 
                    fill_color=heads_colors[j], 
                    fill_opacity=0.7, 
                    stroke_width=1, 
                    stroke_color=WHITE
                )
                column.add(segment)
            column.arrange(DOWN, buff=0)
            vectors.add(column)
        vectors.arrange(RIGHT, buff=0.8)
        vectors.move_to(ORIGIN)
        # Labels
        title_mha = Text("Multi-Head Attention", font_size=36).to_edge(UP)
        title_ffn = Text("Feed-Forward Network", font_size=36).to_edge(UP)
        # --- ANIMATION START ---
        # 1. Intro: Show Input Vectors (0s - 2s)
        self.play(
            DrawBorderThenFill(vectors),
            Write(title_mha),
            run_time=2
        )
        # 2. Fracture: Split into Heads (2s - 4s)
        # Move the rows (heads) apart vertically to show parallel processing
        heads_rows = VGroup()
        for j in range(num_heads):
            row = VGroup(*[vectors[i][j] for i in range(num_vectors)])
            heads_rows.add(row)
        # Animate the split
        self.play(
            heads_rows.animate.arrange(DOWN, buff=1.5),
            run_time=1.5
        )
        # 3. Attention: The Web of Arcs (4s - 8s)
        # Create connections within each head (row)
        connections = VGroup()
        for row in heads_rows:
            # Create arcs between elements in the row
            # Just a few representative arcs to avoid visual clutter
            for i in range(num_vectors):
                for k in range(i + 1, num_vectors):
                    # Vary opacity to imply attention weights
                    opacity = 0.2 + (0.8 * ((i * k) % 3) / 3) 
                    arc = ArcBetweenPoints(
                        start=row[i].get_center(),
                        end=row[k].get_center(),
                        angle=-PI/4,
                        stroke_color=row[0].get_fill_color(),
                        stroke_width=2,
                        stroke_opacity=opacity
                    )
                    connections.add(arc)
        self.play(
            Create(connections, lag_ratio=0.01),
            run_time=2.5
        )
        # Flash the heads to show information update
        self.play(
            heads_rows.animate.set_stroke(color=WHITE, width=4),
            FadeOut(connections),
            run_time=1.0
        )
        self.play(heads_rows.animate.set_stroke(width=1), run_time=0.5)
        # 4. Recombination (8s - 10s)
        # Merge heads back into vectors
        self.play(
            # Move rows back to form columns (manual coordinate target for precision)
            *[
                row.animate.move_to(ORIGIN + UP * (1.5 - j) * 0.6) # Approximate reconstruction
                for j, row in enumerate(heads_rows)
            ],
            run_time=1.5
        )
        # Snap to clean arrangement
        self.play(vectors.animate.arrange(RIGHT, buff=0.8), run_time=0.5)
        # 5. Feed-Forward Network: Isolation & Transformation (10s - 14s)
        self.play(
            ReplacementTransform(title_mha, title_ffn),
            # Spread vectors out to emphasize "Individual" processing
            vectors.animate.arrange(RIGHT, buff=1.5),
            run_time=1.5
        )
        # Visualizing the FFN: Expansion (Matrix Multiply)
        # Transform the stack of squares into one tall rectangle per vector
        tall_rects = VGroup()
        for vec in vectors:
            rect = Rectangle(
                width=0.6, 
                height=3.5, 
                fill_color=BLUE_E, 
                fill_opacity=0.9, 
                stroke_color=WHITE
            )
            rect.move_to(vec.get_center())
            tall_rects.add(rect)
        self.play(
            Transform(vectors, tall_rects),
            run_time=1.5
        )
        # 6. Non-Linearity: The "Fold" (14s - 17.7s)
        # Apply a geometric bend to represent ReLU/Activation
        folded_shapes = VGroup()
        for rect in vectors:
            # Create a V-shape path to represent the fold
            center = rect.get_center()
            left_side = center + LEFT * 0.3 + UP * 1.5
            bottom = center + DOWN * 1.5
            # A "bent" rectangle shape
            points = [
                center + UP * 1.5 + LEFT * 0.3, # Top Left
                center + UP * 1.5 + RIGHT * 0.3,# Top Right
                center + RIGHT * 0.3,           # Mid Right (Bend point)
                center + DOWN * 1.5 + RIGHT * 0.8, # Bottom Right (kicked out)
                center + DOWN * 1.5 + LEFT * 0.2,  # Bottom Left
                center + LEFT * 0.3,            # Mid Left (Bend point)
            ]
            # Use Polygon for the folded shape
            poly = Polygon(*points, color=WHITE, fill_color=TEAL_E, fill_opacity=0.9, stroke_width=2)
            folded_shapes.add(poly)
        label_relu = Text("ReLU Fold", font_size=24, color=YELLOW).next_to(vectors, DOWN)
        self.play(
            Transform(vectors, folded_shapes),
            Write(label_relu),
            run_time=2.5
        )
        self.wait(1)
        
        # Dynamic Duration Hold
        # We wait for the specific audio duration passed by the engine
        self.wait(17.776)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
