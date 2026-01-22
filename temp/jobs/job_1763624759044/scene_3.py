
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Scene 3: Illustrate the necess", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Setup the title
        title = Text("Why Multi-Head Attention?", font_size=40, color=YELLOW)
        title.to_edge(UP)
        # Create the words
        # Source word
        word_source = Text("Bank", font_size=48, color=WHITE)
        word_source.shift(LEFT * 3)
        # Target concepts (representing what the heads focus on)
        # Semantic context
        word_semantic = Text("River", font_size=48, color=WHITE)
        word_semantic.shift(RIGHT * 3 + UP * 1.5)
        # Syntactic role
        word_syntactic = Text("Noun", font_size=48, color=WHITE)
        word_syntactic.shift(RIGHT * 3 + DOWN * 1.5)
        # Create the Attention Beams (Arrows)
        # Head 1: Focuses on Meaning (Blue)
        beam_semantic = Arrow(
            start=word_source.get_right(), 
            end=word_semantic.get_left(), 
            color=BLUE, 
            buff=0.2,
            stroke_width=6
        )
        label_semantic = Text("Meaning", font_size=24, color=BLUE)
        label_semantic.next_to(beam_semantic, UP)
        # Head 2: Focuses on Grammar (Green)
        beam_syntactic = Arrow(
            start=word_source.get_right(), 
            end=word_syntactic.get_left(), 
            color=GREEN, 
            buff=0.2,
            stroke_width=6
        )
        label_syntactic = Text("Grammar", font_size=24, color=GREEN)
        label_syntactic.next_to(beam_syntactic, DOWN)
        # Animation Sequence (Total approx 7 seconds)
        # 1. Setup scene (1s)
        self.play(Write(title), run_time=1)
        self.play(
            FadeIn(word_source), 
            FadeIn(word_semantic), 
            FadeIn(word_syntactic),
            run_time=1
        )
        # 2. Show parallel processing (2s)
        # Create both beams simultaneously to show parallel nature
        self.play(
            Create(beam_semantic),
            Create(beam_syntactic),
            run_time=1.5
        )
        # 3. Label the nuances (2s)
        self.play(
            Write(label_semantic),
            Write(label_syntactic),
            run_time=1.5
        )
        # 4. Emphasize the necessity (1.5s)
        # Pulse the objects to show they are active together
        self.play(
            word_source.animate.scale(1.1),
            beam_semantic.animate.set_stroke(width=8),
            beam_syntactic.animate.set_stroke(width=8),
            run_time=0.75
        )
        self.play(
            word_source.animate.scale(1/1.1),
            beam_semantic.animate.set_stroke(width=6),
            beam_syntactic.animate.set_stroke(width=6),
            run_time=0.75
        )
        self.wait(0.5)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
