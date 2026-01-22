
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("SLO 1: The Limitations of Recu", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Setup geometric elements
        # Inputs (Words) represented as Squares
        inputs = VGroup(*[
            Square(side_length=0.8, color=TEAL, fill_opacity=0.2) 
            for _ in range(4)
        ]).arrange(RIGHT, buff=1.5)
        inputs.shift(DOWN * 1.5)
        # Input Labels (Text objects, NO LaTeX)
        labels = ["x1", "x2", "x3", "x4"]
        input_texts = VGroup(*[
            Text(l, font_size=24).move_to(sq.get_center()) 
            for l, sq in zip(labels, inputs)
        ])
        # RNN Hidden States represented as Circles
        hidden_nodes = VGroup(*[
            Circle(radius=0.4, color=BLUE, fill_opacity=0.5) 
            for _ in range(4)
        ])
        for i, node in enumerate(hidden_nodes):
            node.match_x(inputs[i])
            node.move_to(UP * 0.5 + RIGHT * (inputs[i].get_x() - inputs[0].get_x()) + inputs[0].get_x() * RIGHT * 0) 
            # Ensuring alignment manually to avoid grouping issues
        # Arrows (Input -> Hidden)
        input_arrows = VGroup(*[
            Arrow(start=sq.get_top(), end=node.get_bottom(), buff=0.1, color=TEAL)
            for sq, node in zip(inputs, hidden_nodes)
        ])
        # Arrows (Hidden -> Hidden) - The Sequential Dependency
        hidden_arrows = VGroup(*[
            Arrow(
                start=hidden_nodes[i].get_right(), 
                end=hidden_nodes[i+1].get_left(), 
                buff=0.1, 
                color=YELLOW, 
                stroke_width=6
            )
            for i in range(3)
        ])
        # Title / Explanation
        title = Text("RNN: Sequential Processing", font_size=36).to_edge(UP)
        limitation_text = Text("Cannot Parallelize!", color=RED, font_size=32).next_to(hidden_nodes, UP, buff=0.5)
        # ANIMATION SEQUENCE (Total approx 8 seconds)
        # 1. Setup Inputs (1s)
        self.play(
            Write(title),
            FadeIn(inputs, shift=UP),
            Write(input_texts),
            run_time=1
        )
        # 2. Sequential Processing Loop (4s)
        # Show that Node 2 waits for Node 1, Node 3 waits for Node 2
        for i in range(4):
            # Activate Input Arrow and Node
            anims = [
                Create(input_arrows[i]),
                FadeIn(hidden_nodes[i], scale=0.5)
            ]
            # If not the first node, show the dependency arrow from previous node
            if i > 0:
                anims.append(Create(hidden_arrows[i-1]))
                # Flash the previous node to show it passing info
                anims.append(Indicate(hidden_nodes[i-1], color=YELLOW, scale_factor=1.2))
            self.play(*anims, run_time=0.8)
            # Small pause to emphasize the "Wait"
            # (No wait call, just implicit in the sequential play loop)
        # 3. Highlight Limitation (2s)
        # Group the sequential arrows to flash them
        self.play(
            LaggedStart(
                *[Indicate(arrow, color=RED) for arrow in hidden_arrows],
                lag_ratio=0.2
            ),
            Write(limitation_text),
            run_time=2
        )
        self.wait(1)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
