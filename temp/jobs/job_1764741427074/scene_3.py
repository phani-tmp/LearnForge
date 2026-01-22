
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("SLO 3: High-Level Architecture", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Setup parameters
        block_height = 0.6
        block_width = 2.5
        n_layers = 6
        spacing = 0.1
        # Create Encoder Stack (Left, Blue)
        # We create the VGroup but only add the first one to scene initially
        encoder_stack = VGroup(*[
            Rectangle(height=block_height, width=block_width)
            .set_stroke(BLUE, width=2)
            .set_fill(BLUE, opacity=0.3)
            for _ in range(n_layers)
        ])
        encoder_stack.arrange(UP, buff=spacing)
        encoder_stack.move_to(LEFT * 3)
        # Create Decoder Stack (Right, Teal)
        decoder_stack = VGroup(*[
            Rectangle(height=block_height, width=block_width)
            .set_stroke(TEAL, width=2)
            .set_fill(TEAL, opacity=0.3)
            for _ in range(n_layers)
        ])
        decoder_stack.arrange(UP, buff=spacing)
        decoder_stack.move_to(RIGHT * 3)
        # Labels
        enc_title = Text("Encoder Stack", font_size=30, color=BLUE).next_to(encoder_stack, UP, buff=0.5)
        dec_title = Text("Decoder Stack", font_size=30, color=TEAL).next_to(decoder_stack, UP, buff=0.5)
        # Input/Output Arrows
        input_arrow = Arrow(start=DOWN * 3.5 + LEFT * 3, end=encoder_stack.get_bottom(), color=GRAY)
        input_text = Text("Inputs", font_size=20).next_to(input_arrow, DOWN, buff=0.1)
        dec_in_arrow = Arrow(start=DOWN * 3.5 + RIGHT * 3, end=decoder_stack.get_bottom(), color=GRAY)
        dec_in_text = Text("Outputs (Shifted)", font_size=16).next_to(dec_in_arrow, DOWN, buff=0.1)
        output_arrow = Arrow(start=decoder_stack.get_top(), end=decoder_stack.get_top() + UP * 1.5, color=GRAY)
        output_text = Text("Output Probs", font_size=20).next_to(output_arrow, UP, buff=0.1)
        # Cross Attention Arrow (Connecting the stacks)
        cross_arrow = Arrow(
            start=encoder_stack.get_right(), 
            end=decoder_stack.get_left(), 
            color=YELLOW, 
            buff=0.2,
            stroke_width=6
        )
        cross_text = Text("Attention", font_size=24, color=YELLOW).next_to(cross_arrow, UP, buff=0.1)
        # --- Animation Sequence ---
        # 1. Initialize Base Layers and Inputs
        self.play(
            FadeIn(encoder_stack[0], shift=UP),
            FadeIn(decoder_stack[0], shift=UP),
            GrowArrow(input_arrow),
            Write(input_text),
            GrowArrow(dec_in_arrow),
            Write(dec_in_text),
            run_time=1.5
        )
        # 2. Stack Building (Nx Layers)
        # Animate the replication of layers upwards
        self.play(
            LaggedStart(
                *[TransformFromCopy(encoder_stack[0], encoder_stack[i]) for i in range(1, n_layers)],
                lag_ratio=0.1
            ),
            LaggedStart(
                *[TransformFromCopy(decoder_stack[0], decoder_stack[i]) for i in range(1, n_layers)],
                lag_ratio=0.1
            ),
            run_time=2.0
        )
        # 3. Label Stacks
        self.play(
            Write(enc_title),
            Write(dec_title),
            run_time=1.0
        )
        # 4. Show Connections and Output
        self.play(
            GrowArrow(cross_arrow),
            FadeIn(cross_text),
            GrowArrow(output_arrow),
            FadeIn(output_text),
            run_time=1.5
        )
        self.wait(2)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
