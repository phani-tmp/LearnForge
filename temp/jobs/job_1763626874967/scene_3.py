
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Scene 3: Demonstrate Multi-Hea", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Setup the sentence text
        sentence_group = VGroup(
            Text("She", font_size=40),
            Text("ate", font_size=40),
            Text("the", font_size=40),
            Text("green", font_size=40),
            Text("apple", font_size=40)
        ).arrange(RIGHT, buff=0.6).shift(UP * 0.5)
        # Title
        title = Text("Multi-Head Attention", color=WHITE, font_size=48).to_edge(UP)
        # Head 1: Syntax (Subject -> Verb) - BLUE
        # Connecting "She" to "ate"
        arrow_head1 = CurvedArrow(
            sentence_group[0].get_bottom(), 
            sentence_group[1].get_bottom(), 
            angle=-1.5, 
            color=BLUE
        )
        label_head1 = Text("Head 1: Syntax", color=BLUE, font_size=24)
        label_head1.next_to(sentence_group, DOWN, buff=2.5).to_edge(LEFT, buff=2)
        # Head 2: Semantic (Adjective -> Noun) - GREEN
        # Connecting "green" to "apple"
        arrow_head2 = CurvedArrow(
            sentence_group[3].get_bottom(), 
            sentence_group[4].get_bottom(), 
            angle=-1.5, 
            color=GREEN
        )
        label_head2 = Text("Head 2: Meaning", color=GREEN, font_size=24)
        label_head2.next_to(label_head1, RIGHT, buff=1.5)
        # Head 3: Reference/Context (Subject -> Object) - YELLOW
        # Connecting "She" to "apple" (Long range dependency)
        arrow_head3 = CurvedArrow(
            sentence_group[0].get_bottom(), 
            sentence_group[4].get_bottom(), 
            angle=-1.0, 
            color=YELLOW
        )
        label_head3 = Text("Head 3: Context", color=YELLOW, font_size=24)
        label_head3.next_to(label_head2, RIGHT, buff=1.5)
        # Animation Sequence (Total approx 7-8 seconds)
        self.play(Write(title), run_time=1)
        self.play(FadeIn(sentence_group, shift=DOWN), run_time=1)
        # Reveal Head 1
        self.play(
            Create(arrow_head1), 
            Write(label_head1), 
            run_time=1.5
        )
        # Reveal Head 2
        self.play(
            Create(arrow_head2), 
            Write(label_head2), 
            run_time=1.5
        )
        # Reveal Head 3 (Overlays on top, showing parallel processing)
        self.play(
            Create(arrow_head3), 
            Write(label_head3), 
            run_time=1.5
        )
        self.wait(1)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
