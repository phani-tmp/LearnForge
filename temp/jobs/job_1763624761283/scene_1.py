
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Scene 1: Visualize the limitat", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # 1. Setup the sequence of tokens (Squares)
        tokens = VGroup(*[Square(side_length=0.8, color=BLUE) for _ in range(5)])
        tokens.arrange(RIGHT, buff=0.5)
        tokens.move_to(DOWN * 0.5)
        # Labels for educational clarity
        rnn_label = Text("RNN: Fading Memory", color=RED).scale(0.8).to_edge(UP)
        attn_label = Text("Attention: Global View", color=GREEN).scale(0.8).to_edge(UP)
        # 2. Animation: RNN Sequential Processing (Fading)
        self.play(Create(tokens), Write(rnn_label), run_time=1)
        # Iterate through tokens: highlight current, fade previous
        for i in range(5):
            # Current token becomes active (RED)
            anims = [tokens[i].animate.set_fill(RED, opacity=0.8)]
            # Previous tokens fade (simulating memory loss)
            if i > 0:
                # The further back, the more it fades
                for j in range(i):
                    anims.append(tokens[j].animate.set_opacity(0.2))
            self.play(*anims, run_time=0.4)
        # 3. Transition to Transformer/Attention
        # Reset opacity, change title, highlight last token as "Query" (YELLOW)
        self.play(
            Transform(rnn_label, attn_label),
            tokens.animate.set_opacity(1).set_fill(BLUE, opacity=0).set_color(BLUE),
            tokens[-1].animate.set_color(YELLOW).set_fill(YELLOW, opacity=0.5),
            run_time=1
        )
        # 4. Animation: Global Spotlight (Connections)
        # Draw lines from the last token (current) to ALL previous tokens simultaneously
        connections = VGroup()
        target_token = tokens[-1]
        for i in range(4):
            # Create connecting line
            line = Line(
                start=target_token.get_left(), 
                end=tokens[i].get_center(), 
                color=YELLOW
            )
            connections.add(line)
        self.play(
            Create(connections),
            # Flash previous tokens to show they are being accessed
            tokens[0:4].animate.set_fill(YELLOW, opacity=0.3),
            run_time=1.5
        )
        self.wait(0.5)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
