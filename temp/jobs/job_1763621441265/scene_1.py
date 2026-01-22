
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Visualize the limitations of s", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Setup: Create a sequence of data blocks (squares)
        squares = VGroup(*[Square(side_length=1.2, color=BLUE) for _ in range(4)]).arrange(RIGHT, buff=0.5)
        labels = VGroup(*[Text(str(i+1), color=WHITE).move_to(sq) for i, sq in enumerate(squares)])
        sequence = VGroup(squares, labels).move_to(ORIGIN)
        # Text labels
        label_seq = Text("Sequential: Slow & Linear", color=RED, font_size=36).to_edge(UP)
        label_par = Text("Parallel: Instant Context", color=GREEN, font_size=36).to_edge(UP)
        # 1. Visualize Sequential Processing (RNN style)
        self.play(Create(squares), Write(labels), Write(label_seq), run_time=1)
        # Process one by one: Turn Yellow (active), then Red (bottleneck/fading)
        for i in range(4):
            # Active processing
            self.play(squares[i].animate.set_fill(YELLOW, opacity=0.5), run_time=0.4)
            # Previous ones fade/bottleneck
            if i > 0:
                self.play(squares[i-1].animate.set_fill(RED, opacity=0.2), run_time=0.2)
        # 2. Visualize Parallel Processing (Transformer style)
        # Reset squares to blue and change title
        self.play(
            squares.animate.set_fill(BLUE, opacity=0),
            Transform(label_seq, label_par),
            run_time=1
        )
        # Create connections (Context) - All connect simultaneously
        connections = VGroup()
        for i in range(4):
            for j in range(i + 1, 4):
                # Arc lines representing attention/context between tokens
                arc = Line(squares[i].get_bottom(), squares[j].get_bottom(), color=GREEN, stroke_opacity=0.5)
                arc.add_tip(tip_length=0.15)
                connections.add(arc)
        # Flash everything Green at once (Parallelism)
        self.play(
            squares.animate.set_fill(GREEN, opacity=0.5),
            Create(connections),
            run_time=1.5
        )
        self.wait(1)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
