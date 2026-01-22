
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Interpret self-attention heatm", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Setup the sentence structure
        words = ["The", "animal", "didn't", "cross", "the", "street", "because", "it", "was", "too", "tired."]
        sentence = VGroup(*[Text(w, font_size=32) for w in words])
        sentence.arrange(RIGHT, buff=0.12)
        sentence.to_edge(DOWN, buff=2)
        # Define key indices
        idx_it = 7
        idx_animal = 1
        idx_street = 5
        idx_tired = 10
        # 1. Display Sentence
        self.play(Write(sentence), run_time=1.5)
        self.wait(0.5)
        # 2. Focus on the ambiguous pronoun "it"
        # Identify coordinates for arcs (top of words)
        p_it = sentence[idx_it].get_top() + UP * 0.1
        p_animal = sentence[idx_animal].get_top() + UP * 0.1
        p_street = sentence[idx_street].get_top() + UP * 0.1
        self.play(
            sentence[idx_it].animate.set_color(YELLOW),
            sentence[idx_it].animate.scale(1.2),
            run_time=0.5
        )
        # 3. Visualize Attention Distribution (Initial state: uncertainty)
        # Arcs connecting 'it' to candidate nouns
        arc_animal = Line(p_it, p_animal, path_arc=1.5, stroke_color=WHITE, stroke_opacity=0.3, stroke_width=2)
        arc_street = Line(p_it, p_street, path_arc=1.2, stroke_color=WHITE, stroke_opacity=0.3, stroke_width=2)
        self.play(
            Create(arc_animal),
            Create(arc_street),
            run_time=1
        )
        # 4. Context Processing (The word 'tired' informs the weight)
        self.play(
            Indicate(sentence[idx_tired], color=TEAL, scale_factor=1.2),
            run_time=1
        )
        # 5. Resolve Ambiguity (Dynamic Weighting)
        # Increase weight (opacity/thickness) for 'animal', decrease for 'street'
        self.play(
            # Strengthen connection to 'animal'
            arc_animal.animate.set_stroke(opacity=1, width=8, color=TEAL),
            sentence[idx_animal].animate.set_color(TEAL),
            # Weaken connection to 'street'
            arc_street.animate.set_stroke(opacity=0.1, width=1, color=GRAY),
            # Reset 'it' to match the resolved link
            sentence[idx_it].animate.set_color(TEAL).scale(1/1.2),
            run_time=2
        )
        self.wait(1)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
