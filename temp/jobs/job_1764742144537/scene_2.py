
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("SLO 2: Introduction to the Tra", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Create a sequence of tokens (Squares) representing words in a sentence
        tokens = VGroup(*[Square(side_length=0.8, fill_opacity=0.5, color=BLUE) for _ in range(6)])
        tokens.arrange(RIGHT, buff=0.5)
        # Create labels for the comparison
        label_rnn = Text("RNN: Sequential Processing", font_size=36).to_edge(UP, buff=1)
        label_transformer = Text("Transformer: Parallel + Attention", font_size=36).to_edge(UP, buff=1)
        # --- PHASE 1: RNN (Sequential) ---
        # Show the tokens and the RNN label
        self.play(Write(label_rnn), Create(tokens))
        # Create a processing head (arrow) to visualize sequential nature
        head = Arrow(start=UP, end=DOWN, color=YELLOW).scale(0.5).next_to(tokens[0], UP, buff=0.1)
        self.play(FadeIn(head, scale=0.5), run_time=0.5)
        # Animate the sequential processing loop
        for token in tokens:
            self.play(
                head.animate.next_to(token, UP, buff=0.1),
                token.animate.set_color(GREEN).set_fill(opacity=0.9),
                run_time=0.3,
                rate_func=linear
            )
        self.wait(0.5)
        # --- PHASE 2: Transition ---
        # Reset the scene: Tokens go back to idle (Blue), swap labels
        self.play(
            FadeOut(head),
            tokens.animate.set_color(BLUE).set_fill(opacity=0.5),
            ReplacementTransform(label_rnn, label_transformer),
            run_time=1.0
        )
        # --- PHASE 3: Transformer (Parallel + Attention) ---
        # Create connections between all tokens to represent Self-Attention
        attention_arcs = VGroup()
        for i in range(len(tokens)):
            for j in range(i + 1, len(tokens)):
                # Create arcs connecting every token to every subsequent token
                arc = ArcBetweenPoints(
                    tokens[i].get_center(),
                    tokens[j].get_center(),
                    angle=-PI/4,
                    color=YELLOW,
                    stroke_opacity=0.0, # Start invisible
                    stroke_width=2
                )
                attention_arcs.add(arc)
        # Animate Parallelization: All tokens light up and connect simultaneously
        self.play(
            tokens.animate.set_color(TEAL).set_fill(opacity=1.0),
            attention_arcs.animate.set_stroke(opacity=0.4),
            run_time=1.5,
            rate_func=smooth
        )
        # Pulse the connections to emphasize the "Attention" mechanism
        self.play(
            attention_arcs.animate.set_stroke(opacity=0.8, width=3),
            rate_func=there_and_back,
            run_time=1.0
        )
        self.wait(1)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
