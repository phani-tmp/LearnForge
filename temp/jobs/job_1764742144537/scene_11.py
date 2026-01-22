
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("SLO 11: The Position-wise Feed", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Create title text
        title = Text("Position-wise Feed-Forward Network", font_size=36, color=WHITE)
        title.to_edge(UP)
        # Create the formula text (Using Text, strictly NO LaTeX)
        formula = Text("FFN(x) = max(0, xW1 + b1)W2 + b2", font_size=24, color=GREY_A)
        formula.next_to(title, DOWN)
        # Create input vectors (representing sequence positions)
        # We use rectangles to represent the embedding vectors at each position
        inputs = VGroup()
        for i in range(3):
            vec = Rectangle(width=0.8, height=1.5, fill_color=TEAL, fill_opacity=0.8, stroke_color=WHITE)
            label = Text(f"x{i+1}", font_size=20).move_to(vec.get_center())
            group = VGroup(vec, label)
            inputs.add(group)
        inputs.arrange(RIGHT, buff=1.5)
        inputs.move_to(DOWN * 1)
        # Create hidden layer vectors (Expanded dimension)
        # In Transformer, dimension expands 512 -> 2048 (4x), we visualize as 2x height
        hiddens = VGroup()
        for i in range(3):
            vec = Rectangle(width=0.8, height=3.0, fill_color=BLUE, fill_opacity=0.8, stroke_color=WHITE)
            # Visualizing ReLU: Some parts "active"
            label = Text("ReLU", font_size=16, color=YELLOW).move_to(vec.get_center())
            group = VGroup(vec, label)
            hiddens.add(group)
        hiddens.arrange(RIGHT, buff=1.5)
        hiddens.move_to(DOWN * 0.25) # Centered slightly higher due to height
        # Create output vectors (Projected back to original size)
        outputs = VGroup()
        for i in range(3):
            vec = Rectangle(width=0.8, height=1.5, fill_color=TEAL, fill_opacity=0.8, stroke_color=WHITE)
            label = Text(f"x{i+1}'", font_size=20).move_to(vec.get_center())
            group = VGroup(vec, label)
            outputs.add(group)
        outputs.arrange(RIGHT, buff=1.5)
        outputs.move_to(DOWN * 1)
        # Weights indicators (Arrows indicating the transformation)
        arrows = VGroup()
        for i in range(3):
            arr = Arrow(start=DOWN, end=UP, color=GREY).scale(0.5)
            arr.next_to(inputs[i], UP, buff=0.1)
            arrows.add(arr)
        # Animation Sequence
        self.play(Write(title), FadeIn(formula))
        self.play(FadeIn(inputs, shift=UP))
        self.wait(0.5)
        # Step 1: Expansion (Linear Layer 1)
        # Transform inputs to taller hidden representations
        self.play(
            ReplacementTransform(inputs, hiddens),
            run_time=1.5
        )
        # Step 2: Activation (ReLU)
        # Flash the hidden layers to symbolize activation function
        self.play(
            hiddens.animate.set_color(YELLOW),
            run_time=0.5
        )
        self.play(
            hiddens.animate.set_color(BLUE),
            run_time=0.5
        )
        # Step 3: Compression (Linear Layer 2)
        # Transform hidden back to output size
        self.play(
            ReplacementTransform(hiddens, outputs),
            run_time=1.5
        )
        # Emphasize independence (Position-wise nature)
        # Show that operations happened in parallel columns without crossing
        lines = VGroup()
        for output in outputs:
            line = Line(UP*3, DOWN*3, color=GREY, stroke_opacity=0.2)
            line.move_to(output.get_center())
            lines.add(line)
        self.play(Create(lines), run_time=1)
        self.wait(1)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
