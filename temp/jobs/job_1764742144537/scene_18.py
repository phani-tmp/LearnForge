
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("SLO 18: Complete Data Flow: Tr", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # 1. Setup Architecture Blocks
        encoder_box = Rectangle(height=5, width=3.5, color=BLUE, fill_opacity=0.1).shift(LEFT * 3)
        decoder_box = Rectangle(height=5, width=3.5, color=GREEN, fill_opacity=0.1).shift(RIGHT * 3)
        enc_title = Text("Encoder", font_size=32, color=BLUE).next_to(encoder_box, UP)
        dec_title = Text("Decoder", font_size=32, color=GREEN).next_to(decoder_box, UP)
        # 2. Define Data Objects
        # Input Sequence (Source)
        input_seq = VGroup(*[Square(side_length=0.5, color=TEAL, fill_opacity=0.8) for _ in range(3)])
        input_seq.arrange(RIGHT, buff=0.3).next_to(encoder_box, DOWN, buff=1)
        input_lbl = Text("Inputs", font_size=24).next_to(input_seq, DOWN)
        # Encoded State (Abstract representation of Keys/Values)
        encoded_state = VGroup(*[Circle(radius=0.25, color=YELLOW, fill_opacity=0.8) for _ in range(3)])
        encoded_state.arrange(RIGHT, buff=0.3).move_to(encoder_box)
        # Context passing to Decoder (Cross Attention)
        context_copy = encoded_state.copy()
        # Target Input (Previous Output entering Decoder)
        dec_input = Square(side_length=0.5, color=TEAL, fill_opacity=0.8).next_to(decoder_box, DOWN, buff=1)
        dec_lbl = Text("Prev Output", font_size=24).next_to(dec_input, DOWN)
        # Final Output (Next Token)
        final_out = Square(side_length=0.5, color=PURPLE, fill_opacity=1).next_to(decoder_box, UP, buff=1)
        out_lbl = Text("Prediction", font_size=24).next_to(final_out, UP)
        # --- Animation Sequence ---
        # Scene Start: Show structure
        self.play(
            Create(encoder_box), Create(decoder_box),
            Write(enc_title), Write(dec_title),
            run_time=1
        )
        # Step 1: Encoder Processing
        # Inputs flow up and transform into encoded state
        self.play(FadeIn(input_seq), Write(input_lbl), run_time=0.5)
        self.play(
            input_seq.animate.move_to(encoder_box.get_center()),
            FadeOut(input_lbl),
            run_time=1
        )
        self.play(ReplacementTransform(input_seq, encoded_state), run_time=0.5)
        # Step 2: Cross-Attention Flow
        # Encoded information flows to Decoder, meeting the Decoder Input
        self.play(
            context_copy.animate.move_to(decoder_box.get_center()),
            FadeIn(dec_input),
            dec_input.animate.move_to(decoder_box.get_center().shift(DOWN * 0.5)),
            FadeOut(dec_lbl),
            run_time=1.5
        )
        # Step 3: Decoder Processing & Output
        # Context is consumed, Output emerges
        self.play(
            FadeOut(context_copy),
            ReplacementTransform(dec_input, final_out),
            Write(out_lbl),
            run_time=1.5
        )
        self.wait(1)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
