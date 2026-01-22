
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("SLO 1: The Bottleneck of Recur", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Define colors and styles
                rnn_color = BLUE
                trans_color = YELLOW
                # 1. Setup RNN Section (Top) - Visualizing Sequential Bottleneck
                rnn_title = Text("RNN: Sequential Processing", font_size=36, color=rnn_color)
                rnn_title.to_edge(UP, buff=1.0)
                # Create sequence of tokens (Circles)
                rnn_tokens = VGroup(*[Circle(radius=0.4, color=rnn_color) for _ in range(5)])
                rnn_tokens.arrange(RIGHT, buff=0.6)
                rnn_tokens.next_to(rnn_title, DOWN, buff=0.5)
                # Create arrows representing the Hidden State passing (The Bottleneck)
                rnn_arrows = VGroup()
                for i in range(len(rnn_tokens) - 1):
                    arrow = Arrow(
                        start=rnn_tokens[i].get_right(),
                        end=rnn_tokens[i+1].get_left(),
                        buff=0.1,
                        color=WHITE,
                        stroke_width=3,
                        max_tip_length_to_length_ratio=0.25
                    )
                    rnn_arrows.add(arrow)
                # 2. Setup Transformer Section (Bottom) - Visualizing Parallelism
                trans_title = Text("Transformer: Parallel Processing", font_size=36, color=trans_color)
                trans_title.next_to(rnn_tokens, DOWN, buff=1.5)
                trans_tokens = VGroup(*[Circle(radius=0.4, color=trans_color) for _ in range(5)])
                trans_tokens.arrange(RIGHT, buff=0.6)
                trans_tokens.next_to(trans_title, DOWN, buff=0.5)
                # --- ANIMATION SEQUENCE ---
                # Part A: RNN Animation
                # Show title and empty tokens
                self.play(Write(rnn_title), FadeIn(rnn_tokens))
                # Demonstrate the bottleneck: Steps must happen one after another
                for i in range(len(rnn_tokens)):
                    # 1. Process current token (Fill indicates computation)
                    self.play(
                        rnn_tokens[i].animate.set_fill(rnn_color, opacity=0.8),
                        run_time=0.25
                    )
                    # 2. Pass dependency to next token (Arrow indicates waiting for previous state)
                    if i < len(rnn_tokens) - 1:
                        self.play(Create(rnn_arrows[i]), run_time=0.25)
                self.wait(0.5)
                # Part B: Transformer Animation
                # Show title and empty tokens
                self.play(Write(trans_title), FadeIn(trans_tokens))
                # Demonstrate parallelism: All steps happen simultaneously
                # No arrows needed between tokens as there is no recurrence
                self.play(
                    trans_tokens.animate.set_fill(trans_color, opacity=0.8),
                    run_time=0.6
                )
                # Final comparison pause
                self.wait(2)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
