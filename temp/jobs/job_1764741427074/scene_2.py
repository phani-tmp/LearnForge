
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("SLO 2: The Transformer Solutio", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Setup: Create input tokens (Squares) representing the sequence
        tokens = VGroup(*[Square(side_length=1.0, color=BLUE) for _ in range(5)])
        tokens.arrange(RIGHT, buff=0.5)
        labels = VGroup(*[Text(str(i+1), font_size=24) for i in range(5)])
        for l, t in zip(labels, tokens):
            l.move_to(t)
        sequence_group = VGroup(tokens, labels).move_to(DOWN * 1)
        # Titles
        text_seq = Text("Sequential (Recurrence)", font_size=32).to_edge(UP)
        text_par = Text("Parallel (Attention)", font_size=32).to_edge(UP)
        # Phase 1: Sequential Processing (RNN Style)
        self.add(sequence_group, text_seq)
        sequential_arrows = VGroup()
        for i in range(5):
            # Highlight current token
            self.play(
                tokens[i].animate.set_fill(RED, opacity=0.5),
                run_time=0.2
            )
            # Create dependency arrow to the next token (if not last)
            if i < 4:
                arrow = Arrow(
                    start=tokens[i].get_right(), 
                    end=tokens[i+1].get_left(), 
                    color=RED, 
                    buff=0.1,
                    max_tip_length_to_length_ratio=0.5
                )
                sequential_arrows.add(arrow)
                self.play(Create(arrow), run_time=0.2)
        self.wait(0.5)
        # Phase 2: Transition to Transformer
        # Clear sequential artifacts
        self.play(
            FadeOut(text_seq),
            FadeOut(sequential_arrows),
            tokens.animate.set_fill(BLUE, opacity=0),
            FadeIn(text_par),
            run_time=0.8
        )
        # Phase 3: Parallel Processing (Attention)
        # Create an "Attention Layer" block above
        attention_block = Rectangle(width=7, height=1.2, color=YELLOW)
        attention_block.move_to(UP * 1.5)
        attn_label = Text("Multi-Head Attention", font_size=24, color=YELLOW).move_to(attention_block)
        self.play(Create(attention_block), Write(attn_label), run_time=0.8)
        # Create connection lines from ALL tokens to the block SIMULTANEOUSLY
        connections = VGroup()
        for t in tokens:
            # Line from top of token to bottom of attention block
            line = Line(
                start=t.get_top(), 
                end=[t.get_center()[0], attention_block.get_bottom()[1], 0], 
                color=TEAL
            )
            connections.add(line)
        # Animate Parallelization: All tokens connect and light up at once
        self.play(
            Create(connections),
            tokens.animate.set_fill(TEAL, opacity=0.6),
            attention_block.animate.set_fill(YELLOW, opacity=0.2),
            run_time=1.5
        )
        self.wait(2)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
