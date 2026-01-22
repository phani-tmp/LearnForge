
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Conceptualize the necessity of", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # 1. Setup: Input Sequence (The Data)
        # Representing a sequence of words/data points
        inputs = VGroup(*[Square(side_length=0.8, color=BLUE) for _ in range(5)])
        inputs.arrange(RIGHT, buff=0.2).to_edge(UP)
        input_labels = VGroup(*[Text(str(i+1), font_size=24, color=WHITE) for i in range(5)])
        for label, sq in zip(input_labels, inputs):
            label.move_to(sq.get_center())
        # 2. Setup: The "Fixed Context" Limitation
        # A small box representing the bottleneck of fixed-length vectors
        context_vector = Rectangle(height=1, width=1.5, color=WHITE)
        context_vector.move_to(DOWN * 0.5)
        bottleneck_text = Text("Fixed Limit", font_size=24, color=RED).next_to(context_vector, DOWN)
        # Arrows forcing all inputs into the small context box
        force_arrows = VGroup(*[
            Arrow(start=sq.get_bottom(), end=context_vector.get_top(), color=WHITE, buff=0.1, stroke_width=2)
            for sq in inputs
        ])
        # 3. Setup: Selective Focus (The Solution)
        # An output node that looks directly at specific inputs
        output_node = Circle(radius=0.5, color=GREEN).move_to(DOWN * 1.5)
        output_text = Text("Output", font_size=24, color=GREEN).next_to(output_node, DOWN)
        # An arrow representing 'Attention' or Focus on specific item (e.g., Item 3)
        focus_arrow = Arrow(start=inputs[2].get_bottom(), end=output_node.get_top(), color=YELLOW, stroke_width=6)
        focus_label = Text("Selective Focus", font_size=30, color=YELLOW).move_to(DOWN * 0.5)
        # --- ANIMATION SEQUENCE (Approx 7 seconds) ---
        # A. Introduce Sequence (1.5s)
        self.play(
            Create(inputs, run_time=1),
            Write(input_labels, run_time=1)
        )
        # B. Show the Problem: Cramming everything into a fixed box (2.5s)
        self.play(
            Create(context_vector),
            Create(force_arrows),
            run_time=1
        )
        # Turn red to symbolize information loss/bottleneck
        self.play(
            context_vector.animate.set_fill(RED, opacity=0.6),
            Write(bottleneck_text),
            run_time=1.5
        )
        # C. Show the Solution: Removing the bottleneck for direct focus (3s)
        self.play(
            FadeOut(context_vector),
            FadeOut(force_arrows),
            FadeOut(bottleneck_text),
            FadeIn(output_node),
            FadeIn(output_text),
            run_time=1
        )
        # Highlight the specific input being attended to
        self.play(
            inputs[2].animate.set_fill(YELLOW, opacity=0.5),
            Create(focus_arrow),
            Write(focus_label),
            run_time=1.5
        )
        self.wait(0.5)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
