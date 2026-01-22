
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        
        
        # Educational content
        title = Text("Self-Attention Mechanism", font_size=40, color=WHITE).to_edge(UP)
        self.play(Write(title), run_time=1)
        # Create token sequence
        words = VGroup(*[Text(w, font_size=36) for w in ["The", "bank", "of", "the", "river"]])
        words.arrange(RIGHT, buff=0.8)
        words.move_to(ORIGIN)
        self.play(FadeIn(words, shift=UP, lag_ratio=0.1), run_time=1.5)
        # Highlight the ambiguous word 'bank'
        bank_word = words[1]
        focus_rect = SurroundingRectangle(bank_word, color=BLUE, buff=0.15)
        self.play(Create(focus_rect))
        # Head 1: Semantic Attention (Yellow) - High attention to 'river'
        h1_color = YELLOW
        # Strong connection to 'river'
        arc_river = CurvedArrow(bank_word.get_top(), words[4].get_top(), angle=-1.5, color=h1_color, stroke_width=6)
        # Weak connection to 'The'
        arc_the = CurvedArrow(bank_word.get_top(), words[0].get_top(), angle=1.2, color=h1_color, stroke_width=1.5, tip_length=0.1)
        head1_label = Text("Head 1: Semantic Context", font_size=24, color=h1_color).next_to(arc_river, UP, buff=0.5)
        self.play(
            Create(arc_river),
            Create(arc_the),
            Write(head1_label),
            run_time=2
        )
        # Head 2: Syntactic Attention (Red) - Attention to neighbor 'of'
        h2_color = RED
        arc_of = CurvedArrow(bank_word.get_bottom(), words[2].get_bottom(), angle=1.2, color=h2_color, stroke_width=5)
        head2_label = Text("Head 2: Grammar", font_size=24, color=h2_color).next_to(arc_of, DOWN, buff=0.5)
        self.play(
            Create(arc_of),
            Write(head2_label),
            run_time=1.5
        )
        # Resolve ambiguity
        resolution_text = Text("Ambiguity Resolved: River Bank", font_size=32, color=BLUE).to_edge(DOWN, buff=0.5)
        self.play(
            FadeOut(head2_label),
            Transform(title, resolution_text),
            words[4].animate.set_color(YELLOW),
            run_time=2
        )
        self.wait(2)
        
        
