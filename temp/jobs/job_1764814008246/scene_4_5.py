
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
        # Setup: Scaled Vectors (Input Embeddings)
        # We visualize these as columns of data to represent the vector dimensions
        vectors = VGroup()
        vector_colors = [BLUE, TEAL, GREEN, YELLOW]
        for i, color in enumerate(vector_colors):
            # The container for the vector
            rect = Rectangle(height=2.5, width=0.6, color=color, fill_opacity=0.2)
            # Internal lines representing numerical values/data
            data_lines = VGroup(*[
                Line(start=LEFT*0.15, end=RIGHT*0.15, color=color, stroke_width=2)
                .move_to(rect.get_center() + UP * (j * 0.4 - 0.8))
                for j in range(5)
            ])
            vec_composite = VGroup(rect, data_lines)
            # Arrange horizontally
            vec_composite.move_to(RIGHT * (i - 1.5) * 1.2)
            vectors.add(vec_composite)
        vectors.move_to(ORIGIN)
        vectors_label = Text("Scaled Vectors", font_size=24, color=WHITE).next_to(vectors, DOWN)
        # Setup: Semantic Space (Pseudo-3D Grid)
        # Creating a visual representation of a high-dimensional vector space
        space_origin = DOWN * 1.0 + LEFT * 1.0
        # Axes for 3D perspective projection
        z_axis = Line(space_origin, space_origin + DL * 1.5, color=GREY, stroke_width=2) # Depth axis
        y_axis = Line(space_origin, space_origin + UP * 3.5, color=GREY, stroke_width=2) # Vertical axis
        x_axis = Line(space_origin, space_origin + RIGHT * 5.0, color=GREY, stroke_width=2) # Horizontal axis
        axes = VGroup(x_axis, y_axis, z_axis)
        # Grid lines to enhance the 3D volume effect
        grid = VGroup()
        for i in range(1, 6):
            # Vertical grid lines
            grid.add(Line(space_origin + RIGHT * i, space_origin + RIGHT * i + UP * 3.5, color=GREY, stroke_width=1, stroke_opacity=0.2))
            # Horizontal grid lines
            grid.add(Line(space_origin + UP * (i*0.7), space_origin + UP * (i*0.7) + RIGHT * 5.0, color=GREY, stroke_width=1, stroke_opacity=0.2))
        semantic_space = VGroup(axes, grid)
        space_label = Text("Semantic Space", font_size=24, color=GREY_A).to_corner(UL)
        # Setup: Dots (The Vectors transformed into Space)
        dots = VGroup()
        # Manually defined positions that look good in this perspective projection
        dot_positions = [
            space_origin + RIGHT * 1.0 + UP * 2.0 + DL * 0.2, # Blue position
            space_origin + RIGHT * 2.5 + UP * 1.0 + DL * 0.8, # Teal position
            space_origin + RIGHT * 3.5 + UP * 2.5 + DL * 0.4, # Green position
            space_origin + RIGHT * 1.5 + UP * 0.5 + DL * 1.2, # Yellow position
        ]
        for i, pos in enumerate(dot_positions):
            dot = Dot(point=pos, color=vector_colors[i], radius=0.12)
            # A small ring to make the data point pop
            ring = Circle(radius=0.2, color=vector_colors[i], stroke_width=1, stroke_opacity=0.5).move_to(pos)
            dots.add(VGroup(dot, ring))
        # Setup: Next Block (Positional Encoding)
        pe_box = Rectangle(height=2.5, width=3.0, color=WHITE, fill_color=BLACK, fill_opacity=1)
        pe_text = Text("Positional\nEncoding", font_size=22, line_spacing=1.2).move_to(pe_box.get_center())
        pe_block = VGroup(pe_box, pe_text).to_edge(RIGHT, buff=0.5)
        # Final Text
        complete_text = Text("Data Preparation Complete", font_size=32, color=YELLOW).to_edge(DOWN, buff=1.0)
        # --- Animation Sequence (approx 12.5s) ---
        # 1. Show Vectors lining up (2.0s)
        self.play(
            LaggedStart(
                *[FadeIn(v, shift=UP*0.5) for v in vectors],
                lag_ratio=0.2
            ),
            Write(vectors_label),
            run_time=2.0
        )
        self.wait(0.5)
        # 2. Transform Vectors into Semantic Space (3.0s)
        # The columns morph into points in the 3D grid
        self.play(
            ReplacementTransform(vectors, dots),
            FadeOut(vectors_label),
            Create(semantic_space),
            Write(space_label),
            run_time=3.0
        )
        self.wait(0.5)
        # 3. Flow towards Positional Encoding (2.0s)
        # Group the space and dots, scale them down, and move to the left
        data_group = VGroup(semantic_space, dots)
        self.play(
            data_group.animate.scale(0.65).to_edge(LEFT, buff=1.0),
            FadeIn(pe_block, shift=LEFT),
            run_time=2.0
        )
        # 4. Connect and Conclude (3.0s)
        flow_arrow = Arrow(
            start=data_group.get_right(), 
            end=pe_block.get_left(), 
            buff=0.2, 
            color=WHITE, 
            stroke_width=4
        )
        self.play(GrowArrow(flow_arrow), run_time=1.5)
        self.play(Write(complete_text), run_time=1.5)
        # 5. Hold final state (1.5s)
        self.wait(1.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 12.548
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
