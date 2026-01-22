
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("SLO 3: High-Level Architecture", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Dimensions and positioning
        layer_width = 2.5
        layer_height = 0.6
        buff = 0.1
        encoder_x = -3
        decoder_x = 3
        # Create Encoder Stack (N=6)
        # Using VGroup to treat layers as a single unit for layout
        encoder_stack = VGroup(*[
            Rectangle(width=layer_width, height=layer_height, color=BLUE, fill_opacity=0.2, stroke_width=2)
            for _ in range(6)
        ]).arrange(UP, buff=buff).move_to([encoder_x, 0, 0])
        # Create Decoder Stack (N=6)
        decoder_stack = VGroup(*[
            Rectangle(width=layer_width, height=layer_height, color=TEAL, fill_opacity=0.2, stroke_width=2)
            for _ in range(6)
        ]).arrange(UP, buff=buff).move_to([decoder_x, 0, 0])
        # Text Labels
        enc_title = Text("Encoder", font_size=36, color=BLUE).next_to(encoder_stack, UP, buff=0.5)
        dec_title = Text("Decoder", font_size=36, color=TEAL).next_to(decoder_stack, UP, buff=0.5)
        # Stacking indicators (N=6)
        n_label_enc = Text("N = 6", font_size=28).next_to(encoder_stack, LEFT, buff=0.4)
        n_label_dec = Text("N = 6", font_size=28).next_to(decoder_stack, RIGHT, buff=0.4)
        # Input/Output Labels
        input_lbl = Text("Inputs", font_size=28).next_to(encoder_stack, DOWN, buff=1.0)
        output_lbl = Text("Output Probabilities", font_size=28).next_to(decoder_stack, UP, buff=1.2)
        # I/O Arrows
        input_arrow = Arrow(input_lbl.get_top(), encoder_stack.get_bottom(), color=GRAY, buff=0.1)
        output_arrow = Arrow(decoder_stack.get_top(), output_lbl.get_bottom(), color=GRAY, buff=0.1)
        # Cross Attention Connections (Abstract representation)
        # Lines connecting the top of the Encoder to the side of EACH Decoder layer
        cross_connections = VGroup()
        enc_top = encoder_stack.get_top()
        for layer in decoder_stack:
            # Create a line from Encoder output to each Decoder layer
            line = Line(
                start=enc_top, 
                end=layer.get_left(), 
                color=YELLOW, 
                stroke_width=2, 
                stroke_opacity=0.6
            )
            cross_connections.add(line)
        # Animation Sequence (Total ~13.456s)
        # 1. Build the Architecture (3.0s)
        # Show layers stacking up to emphasize depth
        self.play(
            LaggedStart(*[Create(r) for r in encoder_stack], lag_ratio=0.15),
            LaggedStart(*[Create(r) for r in decoder_stack], lag_ratio=0.15),
            run_time=3.0
        )
        # 2. Labeling the Stacks (2.5s)
        self.play(
            Write(enc_title),
            Write(dec_title),
            FadeIn(n_label_enc, shift=RIGHT),
            FadeIn(n_label_dec, shift=LEFT),
            run_time=2.5
        )
        # 3. Input Processing (1.5s)
        self.play(
            FadeIn(input_lbl, shift=UP),
            GrowArrow(input_arrow),
            run_time=1.5
        )
        # 4. Encoder Information Flow (1.5s)
        # Visualize data moving up the stack
        enc_flow_line = Line(encoder_stack.get_bottom(), encoder_stack.get_top(), color=YELLOW)
        self.play(
            ShowPassingFlash(enc_flow_line.copy().set_stroke(width=6, opacity=0.8), time_width=0.5),
            run_time=1.5
        )
        # 5. Cross-Attention Mechanism (2.0s)
        # Show the connection from Encoder to all Decoder layers
        self.play(
            LaggedStart(*[Create(line) for line in cross_connections], lag_ratio=0.1),
            run_time=2.0
        )
        # 6. Decoder Processing (1.5s)
        # Visualize data moving up the decoder stack
        dec_flow_line = Line(decoder_stack.get_bottom(), decoder_stack.get_top(), color=YELLOW)
        self.play(
            ShowPassingFlash(dec_flow_line.copy().set_stroke(width=6, opacity=0.8), time_width=0.5),
            run_time=1.5
        )
        # 7. Final Output (1.456s)
        self.play(
            GrowArrow(output_arrow),
            Write(output_lbl),
            run_time=1.456
        )
        
        # Dynamic Duration Hold
        # We wait for the specific audio duration passed by the engine
        self.wait(13.456)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
