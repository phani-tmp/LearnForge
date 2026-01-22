
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("SLO 2: The Transformer High-Le", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        enc_color = BLUE
        dec_color = TEAL
        arrow_color = YELLOW
        # Parameters for the stacks
        n_layers = 6
        box_height = 0.5
        box_width = 2.2
        buff = 0.08
        # Create Encoder Stack (Left)
        encoders = VGroup(*[
            Rectangle(
                height=box_height, 
                width=box_width, 
                color=enc_color, 
                fill_opacity=0.5, 
                stroke_width=2
            )
            for _ in range(n_layers)
        ]).arrange(UP, buff=buff).move_to(LEFT * 2.5)
        # Create Decoder Stack (Right)
        decoders = VGroup(*[
            Rectangle(
                height=box_height, 
                width=box_width, 
                color=dec_color, 
                fill_opacity=0.5, 
                stroke_width=2
            )
            for _ in range(n_layers)
        ]).arrange(UP, buff=buff).move_to(RIGHT * 2.5)
        # Labels
        enc_title = Text("Encoder Stack", font_size=28, color=enc_color).next_to(encoders, UP)
        dec_title = Text("Decoder Stack", font_size=28, color=dec_color).next_to(decoders, UP)
        nx_enc = Text("Nx", font_size=24).next_to(encoders, LEFT)
        nx_dec = Text("Nx", font_size=24).next_to(decoders, RIGHT)
        # Input/Output Flow
        input_arrow = Arrow(
            start=encoders.get_bottom() + DOWN * 1.2, 
            end=encoders.get_bottom(), 
            color=GREY
        )
        input_lbl = Text("Inputs", font_size=20).next_to(input_arrow, DOWN)
        output_arrow = Arrow(
            start=decoders.get_top(), 
            end=decoders.get_top() + UP * 1.2, 
            color=GREY
        )
        output_lbl = Text("Output Probabilities", font_size=20).next_to(output_arrow, UP)
        # Attention Connection (Top of Encoder -> Side of Decoder)
        # Represents the Key/Value matrices passed from Encoder to Decoder
        connection = CurvedArrow(
            start_point=encoders.get_top(),
            end_point=decoders.get_left(),
            angle=-TAU/4, # Arcs upwards and over
            color=arrow_color
        )
        conn_lbl = Text("Attention", font_size=20, color=arrow_color).next_to(connection, UP, buff=0.05)
        # Animation Sequence
        # 1. Build Encoder Stack and Input
        self.play(
            FadeIn(input_arrow, shift=UP*0.5),
            Write(input_lbl),
            LaggedStart(
                *[FadeIn(e, shift=UP*0.2) for e in encoders], 
                lag_ratio=0.1
            ),
            run_time=2
        )
        self.play(Write(enc_title), Write(nx_enc), run_time=1)
        # 2. Build Decoder Stack
        self.play(
            LaggedStart(
                *[FadeIn(d, shift=UP*0.2) for d in decoders], 
                lag_ratio=0.1
            ),
            run_time=1.5
        )
        self.play(Write(dec_title), Write(nx_dec), run_time=1)
        # 3. Show Connection and Output
        self.play(
            Create(connection),
            FadeIn(conn_lbl),
            GrowArrow(output_arrow),
            Write(output_lbl),
            run_time=2
        )
        self.wait(1)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
