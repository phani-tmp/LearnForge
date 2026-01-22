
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
        # Constants for layout
        num_positions = 3
        spacing = 4.0
        start_x = -spacing
        # 1. Setup Word Vectors (Inputs)
        # Represented as colored rectangles with labels
        input_vectors = VGroup()
        input_labels = VGroup()
        for i in range(num_positions):
            # Vector representation
            vec = Rectangle(width=1.2, height=2.0, color=BLUE, fill_opacity=0.3, stroke_width=2)
            # Label
            label = Text(f"Word {i+1}", font_size=24, color=WHITE)
            # Group and Position
            group = VGroup(vec, label)
            # Position logic: Centered horizontally based on index
            x_pos = start_x + (i * spacing)
            group.move_to(RIGHT * x_pos + DOWN * 2.5)
            label.move_to(vec.get_center())
            input_vectors.add(vec)
            input_labels.add(label)
        # 2. Setup Feed-Forward Network Icons
        # Identical icons to represent shared parameters
        ffn_icons = VGroup()
        for i in range(num_positions):
            x_pos = start_x + (i * spacing)
            # Container
            box = Rectangle(width=2.5, height=2.0, color=YELLOW, stroke_width=3)
            # Internal "Neural Net" visual
            # Bottom nodes
            nodes_bot = VGroup(*[Circle(radius=0.1, color=GREY_B, fill_opacity=1) for _ in range(3)])
            nodes_bot.arrange(RIGHT, buff=0.3)
            nodes_bot.move_to(box.get_center() + DOWN * 0.5)
            # Top nodes
            nodes_top = VGroup(*[Circle(radius=0.1, color=GREY_B, fill_opacity=1) for _ in range(3)])
            nodes_top.arrange(RIGHT, buff=0.3)
            nodes_top.move_to(box.get_center() + UP * 0.5)
            # Edges (Dense connections)
            edges = VGroup()
            for nb in nodes_bot:
                for nt in nodes_top:
                    line = Line(nb.get_center(), nt.get_center(), stroke_width=1, color=GREY_C)
                    edges.add(line)
            # Label
            ffn_text = Text("FFN", font_size=20, color=YELLOW).move_to(box.get_top() + UP * 0.3)
            icon = VGroup(box, edges, nodes_bot, nodes_top, ffn_text)
            icon.move_to(RIGHT * x_pos) # Center of screen vertically
            ffn_icons.add(icon)
        # 3. Setup Output Vectors
        output_vectors = VGroup()
        for i in range(num_positions):
            x_pos = start_x + (i * spacing)
            out_vec = Rectangle(width=1.2, height=2.0, color=GREEN, fill_opacity=0.3, stroke_width=2)
            out_vec.move_to(RIGHT * x_pos + UP * 2.5)
            output_vectors.add(out_vec)
        # 4. Vertical Lane Separators
        separators = VGroup()
        for i in range(num_positions - 1):
            # Place line between positions
            x_pos = start_x + (i * spacing) + (spacing / 2)
            sep = Line(start=UP * 3.5, end=DOWN * 3.5, color=GREY, stroke_width=2, stroke_opacity=0.5)
            separators.add(sep)
        # ANIMATION SEQUENCE (Total ~13.5s)
        # 0s - 2.5s: Introduce Word Vectors moving up slightly
        self.play(
            FadeIn(input_vectors, shift=UP),
            Write(input_labels),
            run_time=2.5
        )
        # 2.5s - 5.0s: FFN Icons appear (Shared Parameters)
        # Animate them appearing to show they are the "same
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 13.508
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
