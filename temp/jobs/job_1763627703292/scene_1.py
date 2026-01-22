
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Illustrate the limitations of ", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # 1. Setup Objects
        # Representing a long sentence as many squares
        input_sequence = VGroup(*[Square(side_length=0.5, color=BLUE, fill_opacity=0.8) for _ in range(8)])
        input_sequence.arrange(RIGHT, buff=0.1)
        input_sequence.move_to(LEFT * 4)
        input_label = Text("Long Input Sequence", color=BLUE).scale(0.6).next_to(input_sequence, UP)
        # The fixed-size context vector (Constraint)
        context_vector = Circle(radius=0.8, color=YELLOW, fill_opacity=0.3)
        context_vector.move_to(ORIGIN)
        vector_label = Text("Fixed Size Vector", color=YELLOW).scale(0.6).next_to(context_vector, UP)
        # Warning text for the limitation
        warning_text = Text("BOTTLENECK: Information Loss", color=RED).scale(0.7).move_to(DOWN * 2)
        # 2. Animation Sequence (approx 7 seconds)
        # Show the long input and the fixed container
        self.play(
            Create(input_sequence, run_time=1.5),
            Write(input_label, run_time=1)
        )
        self.play(
            Create(context_vector),
            Write(vector_label),
            run_time=1.5
        )
        # Illustrate the "Squeeze": Inputs try to fit into the fixed circle
        # The Circle turns RED to visualize the inability to hold all information (Overload)
        self.play(
            input_sequence.animate.move_to(context_vector.get_center()).scale(0.1).set_opacity(0),
            context_vector.animate.set_color(RED).set_fill(RED, opacity=0.8),
            run_time=2.5
        )
        # Final conclusion text
        self.play(
            Write(warning_text),
            run_time=1.5
        )
        self.wait(0.5)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
