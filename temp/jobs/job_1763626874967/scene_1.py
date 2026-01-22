
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Scene 1: Illustrate the limita", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # 1. Setup Labels
        rnn_label = Text("RNN: Sequential Processing", font_size=36, color=RED).to_edge(UP)
        trans_label = Text("Transformer: Global Context", font_size=36, color=GREEN).shift(DOWN * 0.5)
        # 2. Create Token Sequences (Squares)
        # Top row for RNN
        rnn_tokens = VGroup(*[Square(side_length=0.8, color=BLUE) for _ in range(5)])
        rnn_tokens.arrange(RIGHT, buff=0.5).shift(UP * 1.5)
        # Bottom row for Transformer
        trans_tokens = VGroup(*[Square(side_length=0.8, color=BLUE) for _ in range(5)])
        trans_tokens.arrange(RIGHT, buff=0.5).shift(DOWN * 2.0)
        # 3. Start Scene
        self.play(Write(rnn_label), Create(rnn_tokens), run_time=1.0)
        # 4. Animate RNN (Sequential Fading Memory)
        # Logic: Current token becomes YELLOW (active), previous becomes RED (forgotten)
        for i in range(5):
            animations = [rnn_tokens[i].animate.set_fill(YELLOW, opacity=1.0)]
            if i > 0:
                # The previous token "fades" to RED to represent memory loss
                animations.append(rnn_tokens[i-1].animate.set_fill(RED, opacity=0.3))
            self.play(*animations, run_time=0.5)
        # 5. Animate Transformer (All-at-Once)
        self.play(Write(trans_label), Create(trans_tokens), run_time=1.0)
        # Create a "Spotlight" rectangle representing attention
        spotlight = Rectangle(width=7, height=1.5, color=YELLOW).move_to(trans_tokens)
        # Logic: Activate all tokens simultaneously
        self.play(
            trans_tokens.animate.set_fill(GREEN, opacity=1.0), # All tokens processed at once
            Create(spotlight),                                 # Global context window
            run_time=1.5
        )
        self.wait(1)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
