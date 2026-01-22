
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
        # Create main title and formula text (Text only, no LaTeX)
        title = Text("Positional Encoding Mechanism", font_size=36).to_edge(UP)
        formula_even = Text("Even Indices (2i): Sine", font_size=24, color=BLUE).next_to(title, DOWN, buff=0.5).shift(LEFT * 3)
        formula_odd = Text("Odd Indices (2i+1): Cosine", font_size=24, color=GREEN).next_to(title, DOWN, buff=0.5).shift(RIGHT * 3)
        # Create Axes for Sine and Cosine
        # Left side: Sine
        ax_sin = Axes(
            x_range=[0, 6.5, 1],
            y_range=[-1.5, 1.5, 1],
            x_length=5,
            y_length=2.5,
            axis_config={"include_tip": False, "color": GREY}
        ).next_to(formula_even, DOWN, buff=0.5)
        graph_sin = ax_sin.plot(lambda x: np.sin(x), color=BLUE)
        label_sin = Text("sin(pos)", font_size=20, color=BLUE).next_to(graph_sin, UP, buff=0.1)
        # Right side: Cosine
        ax_cos = Axes(
            x_range=[0, 6.5, 1],
            y_range=[-1.5, 1.5, 1],
            x_length=5,
            y_length=2.5,
            axis_config={"include_tip": False, "color": GREY}
        ).next_to(formula_odd, DOWN, buff=0.5)
        graph_cos = ax_cos.plot(lambda x: np.cos(x), color=GREEN)
        label_cos = Text("cos(pos)", font_size=20, color=GREEN).next_to(graph_cos, UP, buff=0.1)
        # Group graphs
        graphs = VGroup(ax_sin, graph_sin, label_sin, ax_cos, graph_cos, label_cos)
        # Create the Embedding Vector (Row of squares)
        vector_boxes = VGroup(*[Square(side_length=0.8, color=WHITE) for _ in range(6)])
        vector_boxes.arrange(RIGHT, buff=0.1).to_edge(DOWN, buff=1.0)
        # Indices labels
        indices = VGroup()
        for i, box in enumerate(vector_boxes):
            idx_text = Text(str(i), font_size=16, color=GREY).next_to(box, DOWN, buff=0.1)
            indices.add(idx_text)
        vector_group = VGroup(vector_boxes, indices)
        # ANIMATION SEQUENCE (Total ~15s)
        # 1. Setup (3s)
        self.play(Write(title), run_time=1)
        self.play(
            FadeIn(formula_even), 
            FadeIn(formula_odd),
            Create(graphs),
            run_time=2
        )
        # 2. Introduce Vector (2s)
        self.play(Create(vector_boxes), Write(indices), run_time=2)
        # 3. The Mechanism: Populating slots (10s)
        # We will simulate picking a position 'pos' on the graph and mapping it to the vector
        pos_x = 2.0  # Arbitrary position on the wave
        dot_sin = Dot(color=BLUE).move_to(ax_sin.c2p(pos_x, np.sin(pos_x)))
        dot_cos = Dot(color=GREEN).move_to(ax_cos.c2p(pos_x, np.cos(pos_x)))
        # Vertical line to show the "read" position
        line_sin = Line(ax_sin.c2p(pos_x, 0), dot_sin.get_center(), color=BLUE, stroke_opacity=0.5)
        line_cos = Line(ax_cos.c2p(pos_x, 0), dot_cos.get_center(), color=GREEN, stroke_opacity=0.5)
        self.play(
            Create(dot_sin), Create(line_sin),
            Create(dot_cos), Create(line_cos),
            run_time=1
        )
        # Loop through indices to show the alternating pattern
        # We do indices 0, 1, 2, 3
        for i in range(4):
            box = vector_boxes[i]
            is_even = (i % 2 == 0)
            if is_even:
                # Source is Sine
                source_dot = dot_sin
                color = BLUE
                val_text = Text("sin", font_size=18, color=color)
                flash_target = formula_even
            else:
                # Source is Cosine
                source_dot = dot_cos
                color = GREEN
                val_text = Text("cos", font_size=18, color=color)
                flash_target = formula_odd
            # Create a temporary dot to travel
            travel_dot = Dot(color=color).move_to(source_dot.get_center())
            # Highlight the rule
            self.play(Indicate(flash_target, color=color), run_time=0.5)
            # Move dot to box
            self.play(
                travel_dot.animate.move_to(box.get_center()),
                run_time=0.8
            )
            # Transform dot into value text
            val_text.move_to(box.get_center())
            self.play(ReplacementTransform(travel_dot, val_text), run_time=0.5)
        # Final pause to observe result
        self.wait(1.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 15.236
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
