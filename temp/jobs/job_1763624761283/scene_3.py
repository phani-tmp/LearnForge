
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Scene 3: Illustrate Multi-Head", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Create the sentence text
        w1 = Text("The", font_size=36)
        w2 = Text("big", font_size=36)
        w3 = Text("dog", font_size=36)
        w4 = Text("ran", font_size=36)
        w5 = Text("fast", font_size=36)
        # Group and arrange words horizontally
        sentence = VGroup(w1, w2, w3, w4, w5).arrange(RIGHT, buff=0.8)
        sentence.move_to(ORIGIN)
        # HEAD 1: SYNTAX (BLUE) - Capturing grammatical modifiers
        # Arcs connecting "The" -> "dog" and "big" -> "dog"
        # Using negative angle to curve upwards
        arc_blue_1 = CurvedArrow(w1.get_top(), w3.get_top(), angle=-1.2, color=BLUE)
        arc_blue_2 = CurvedArrow(w2.get_top(), w3.get_top(), angle=-1.0, color=BLUE)
        head1_group = VGroup(arc_blue_1, arc_blue_2)
        # Label for Head 1
        label_head1 = Text("Head 1: Syntax", font_size=24, color=BLUE)
        label_head1.next_to(sentence, UP, buff=1.5)
        # HEAD 2: SEMANTICS (RED) - Capturing action relationships
        # Arcs connecting "dog" -> "ran" and "ran" -> "fast"
        # Using positive angle to curve downwards
        arc_red_1 = CurvedArrow(w3.get_bottom(), w4.get_bottom(), angle=1.0, color=RED)
        arc_red_2 = CurvedArrow(w4.get_bottom(), w5.get_bottom(), angle=1.0, color=RED)
        head2_group = VGroup(arc_red_1, arc_red_2)
        # Label for Head 2
        label_head2 = Text("Head 2: Meaning", font_size=24, color=RED)
        label_head2.next_to(sentence, DOWN, buff=1.5)
        # ANIMATION SEQUENCE (Total approx 7 seconds)
        # 1. Write the sentence (1.5s)
        self.play(Write(sentence), run_time=1.5)
        # 2. Show "Parallel Processing" by creating both heads simultaneously (2.5s)
        # This demonstrates the model looking at different features at the same time
        self.play(
            Create(head1_group),
            FadeIn(label_head1, shift=DOWN),
            Create(head2_group),
            FadeIn(label_head2, shift=UP),
            run_time=2.5
        )
        # 3. Highlight the multi-perspective nature (2s)
        # Pulse the groups to emphasize active attention
        self.play(
            head1_group.animate.set_stroke(width=6),
            head2_group.animate.set_stroke(width=6),
            run_time=1
        )
        self.play(
            head1_group.animate.set_stroke(width=4),
            head2_group.animate.set_stroke(width=4),
            run_time=1
        )
        self.wait(1)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
