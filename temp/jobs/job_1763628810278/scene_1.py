
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Scene 1: Visualize the limitat", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Setup text data
        words = ["The", "red", "apple", "was", "very", "tasty"]
        sentence = VGroup(*[Text(w, font_size=40, color=WHITE) for w in words])
        sentence.arrange(RIGHT, buff=0.4)
        # Labels
        label_rnn = Text("Sequential (RNN)", font_size=32, color=RED).to_edge(UP)
        label_transformer = Text("Global View (Transformer)", font_size=32, color=BLUE).to_edge(UP)
        # Animation 1: Sequential Processing (RNN)
        self.play(Write(sentence), FadeIn(label_rnn), run_time=1.0)
        # Create a scanner box to represent step-by-step processing
        scanner = Rectangle(height=0.8, width=1.2, color=RED)
        scanner.move_to(sentence[0])
        self.play(Create(scanner), run_time=0.5)
        # Move scanner sequentially (Limitations)
        for i in range(1, 4):
            self.play(scanner.animate.move_to(sentence[i]), run_time=0.4)
        # Animation 2: Parallel Processing (Transformer)
        # Transition: Remove scanner, switch label, turn text Blue
        self.play(
            FadeOut(scanner),
            ReplacementTransform(label_rnn, label_transformer),
            sentence.animate.set_color(BLUE),
            run_time=1.0
        )
        # Visualizing Long-Range Dependency ("apple" -> "tasty")
        # Indices: 2 (apple) and 5 (tasty)
        word_start = sentence[2]
        word_end = sentence[5]
        # Create connection arc
        connection = Arrow(
            start=word_start.get_top(),
            end=word_end.get_top(),
            path_arc=-1.5,
            color=YELLOW,
            buff=0.1,
            stroke_width=4
        )
        # Flash specific words and draw connection simultaneously
        self.play(
            word_start.animate.set_color(YELLOW).scale(1.2),
            word_end.animate.set_color(YELLOW).scale(1.2),
            Create(connection),
            run_time=1.5
        )
        self.wait(1)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
