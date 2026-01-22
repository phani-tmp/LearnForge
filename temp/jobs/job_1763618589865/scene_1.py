
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Visualize the limitations of s", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Create objects for RNN (Left) and Transformer (Right)
        rnn_label = Text("RNN: Sequential & Forgetting", font_size=24).move_to(UP * 3 + LEFT * 3.5)
        trans_label = Text("Transformer: Parallel & Spotlight", font_size=24).move_to(UP * 3 + RIGHT * 3.5)
        # Create token squares
        rnn_tokens = VGroup(*[Square(side_length=0.6) for _ in range(6)]).arrange(RIGHT, buff=0.2).move_to(LEFT * 3.5)
        trans_tokens = VGroup(*[Square(side_length=0.6) for _ in range(6)]).arrange(RIGHT, buff=0.2).move_to(RIGHT * 3.5)
        # Initial state
        self.play(
            Write(rnn_label), Write(trans_label),
            Create(rnn_tokens), Create(trans_tokens),
            run_time=1.5
        )
        # --- RNN Animation: Sequential Processing ---
        # Highlighting tokens one by one, with earlier ones fading (forgetting)
        for i in range(len(rnn_tokens)):
            # Current token processes (lights up)
            anim_current = rnn_tokens[i].animate.set_fill(RED, opacity=1.0).set_stroke(color=RED)
            # Previous tokens fade (simulating "vanishing gradient" / memory loss)
            if i > 0:
                anim_fade = rnn_tokens[:i].animate.set_fill(RED, opacity=0.2 - (0.03 * i))
                self.play(anim_current, anim_fade, run_time=0.5)
            else:
                self.play(anim_current, run_time=0.5)
        # --- Transformer Animation: Parallel & Spotlight ---
        # 1. Parallel Processing: All light up at once
        self.play(
            trans_tokens.animate.set_fill(BLUE, opacity=0.8).set_stroke(color=BLUE),
            run_time=0.8
        )
        # 2. Spotlight Mechanism: Direct connection regardless of distance
        # Focusing from the last token (query) to the first token (relevant info)
        last_token = trans_tokens[-1]
        first_token = trans_tokens[0]
        third_token = trans_tokens[2]
        # Create "Spotlight" beams
        beam1 = Line(last_token.get_top(), first_token.get_top(), color=YELLOW, stroke_width=5, stroke_opacity=0.8)
        beam2 = Line(last_token.get_top(), third_token.get_top(), color=YELLOW, stroke_width=2, stroke_opacity=0.5)
        # Visualizing the attention weights
        self.play(
            Create(beam1),
            Create(beam2),
            first_token.animate.set_fill(YELLOW, opacity=1), # High attention
            third_token.animate.set_fill(YELLOW, opacity=0.5), # Medium attention
            run_time=1.5
        )
        self.wait(2)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
