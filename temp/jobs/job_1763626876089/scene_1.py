
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Scene 1: Visualizing Contextua", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # 1. Setup the sentence using individual Text objects for control
        word1 = Text("The", font_size=40)
        word2 = Text("animal", font_size=40)
        word3 = Text("rested", font_size=40)
        word4 = Text("because", font_size=40)
        word5 = Text("it", font_size=40)
        word6 = Text("was", font_size=40)
        word7 = Text("tired", font_size=40)
        # Group and arrange the sentence
        sentence = VGroup(word1, word2, word3, word4, word5, word6, word7)
        sentence.arrange(RIGHT, buff=0.15)
        # 2. Create the visual indicators (Spotlights and Arrows)
        # A yellow box for the ambiguous word 'it'
        spotlight_source = Rectangle(color=YELLOW, height=word5.height + 0.3, width=word5.width + 0.2)
        spotlight_source.move_to(word5)
        # A green box for the target word 'animal'
        spotlight_target = Rectangle(color=GREEN, height=word2.height + 0.3, width=word2.width + 0.2)
        spotlight_target.move_to(word2)
        # An arrow connecting 'it' back to 'animal'
        # Start slightly below the words to avoid overlapping text
        arrow_start = word5.get_bottom() + DOWN * 0.2
        arrow_end = word2.get_bottom() + DOWN * 0.2
        attention_arrow = Arrow(start=arrow_start, end=arrow_end, color=BLUE, buff=0.1)
        # Explanatory text
        label = Text("Context Resolved", font_size=24, color=BLUE)
        label.next_to(attention_arrow, DOWN)
        # 3. Animation Sequence (Total time approx 6-7 seconds)
        # Display the sentence
        self.play(Write(sentence), run_time=1.5)
        # Highlight the ambiguous word 'it'
        self.play(
            Create(spotlight_source),
            word5.animate.set_color(YELLOW),
            run_time=1.0
        )
        # Draw the attention connection to 'animal'
        self.play(
            GrowArrow(attention_arrow),
            run_time=1.0
        )
        # Highlight the target 'animal' and resolve ambiguity
        self.play(
            Create(spotlight_target),
            word2.animate.set_color(GREEN),
            word5.animate.set_color(GREEN), # 'it' turns green to show resolution
            spotlight_source.animate.set_color(GREEN),
            Write(label),
            run_time=1.5
        )
        # Hold to finish
        self.wait(1.5)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
