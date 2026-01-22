
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("SLO 3: High-Level Architecture", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Create the high-level blocks for the Encoder-Decoder architecture
        encoder = Rectangle(height=4, width=2.5, color=BLUE, fill_opacity=0.5)
        decoder = Rectangle(height=4, width=2.5, color=GREEN, fill_opacity=0.5)
        # Position them
        encoder.shift(LEFT * 2)
        decoder.shift(RIGHT * 2)
        # Labels (using Text, not Text as per constraints)
        enc_text = Text("ENCODER", font_size=24, weight="BOLD").next_to(encoder, UP)
        dec_text = Text("DECODER", font_size=24, weight="BOLD").next_to(decoder, UP)
        # Group for animation
        architecture = VGroup(encoder, decoder, enc_text, dec_text)
        # Input and Output representations
        input_seq = Text("Input Sequence", font_size=20, color=BLUE_A).next_to(encoder, LEFT, buff=1)
        output_seq = Text("Output Sequence", font_size=20, color=GREEN_A).next_to(decoder, RIGHT, buff=1)
        # Connection lines (representing the flow/attention)
        connection = Arrow(start=encoder.get_right(), end=decoder.get_left(), color=YELLOW, buff=0.1)
        connection_label = Text("Context / Attention", font_size=16, color=YELLOW).next_to(connection, UP, buff=0.1)
        # Animation Sequence
        # 1. Introduce the Architecture
        self.play(
            FadeIn(encoder, shift=UP),
            FadeIn(decoder, shift=UP),
            Write(enc_text),
            Write(dec_text),
            run_time=1.5
        )
        # 2. Show Input entering the Encoder
        self.play(FadeIn(input_seq, shift=RIGHT), run_time=1)
        self.play(
            input_seq.animate.move_to(encoder.get_center()).scale(0.5).set_opacity(0),
            encoder.animate.set_fill(opacity=0.8),
            run_time=1
        )
        # 3. Transfer information (The "Paradigm" link)
        self.play(
            encoder.animate.set_fill(opacity=0.5),
            GrowArrow(connection),
            FadeIn(connection_label),
            run_time=1
        )
        # Flash to emphasize data transfer
        self.play(
            ShowPassingFlash(connection.copy().set_color(WHITE).set_stroke(width=5), time_width=0.5),
            decoder.animate.set_fill(opacity=0.8),
            run_time=1
        )
        # 4. Show Output emerging from Decoder
        output_seq.move_to(decoder.get_center()).scale(0.5).set_opacity(0)
        self.play(
            decoder.animate.set_fill(opacity=0.5),
            output_seq.animate.next_to(decoder, RIGHT, buff=1).scale(2).set_opacity(1),
            run_time=1.5
        )
        self.wait(1)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
