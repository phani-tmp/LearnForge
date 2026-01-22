
from manim import *
import numpy as np
import random
import math

# Optional imports (will work if installed)
try:
    from manim_physics import *
except ImportError:
    pass
try:
    from manim_chemistry import *
except ImportError:
    pass
try:
    from manim_ml.neural_network import NeuralNetwork, FeedForwardLayer
except ImportError:
    pass

class MyScene(MovingCameraScene):
    def construct(self):
        # Header setup
        header = Text("SLO 2: High-Level Overview: Th", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # 1. SETUP: Create the Encoder and Decoder Stacks
        # Visual style: Stack of 6 translucent rectangles
        enc_color = BLUE
        dec_color = TEAL
        # Create Encoder Stack (Left)
        encoder_stack = VGroup(*[
            Rectangle(height=0.6, width=2.5, fill_color=enc_color, fill_opacity=0.3, stroke_color=BLUE_E, stroke_width=2)
            for _ in range(6)
        ]).arrange(UP, buff=0.1).shift(LEFT * 3.5 + DOWN * 0.5)
        encoder_label = Text("Encoder", font_size=24, color=enc_color).next_to(encoder_stack, UP)
        # Create Decoder Stack (Right)
        decoder_stack = VGroup(*[
            Rectangle(height=0.6, width=2.5, fill_color=dec_color, fill_opacity=0.3, stroke_color=TEAL_E, stroke_width=2)
            for _ in range(6)
        ]).arrange(UP, buff=0.1).shift(RIGHT * 3.5 + DOWN * 0.5)
        decoder_label = Text("Decoder", font_size=24, color=dec_color).next_to(decoder_stack, UP)
        # 2. SETUP: The Central Context Matrix
        # Represents N x d floating point numbers
        matrix_vals = VGroup()
        for i in range(4): # Rows
            row = VGroup()
            for j in range(3): # Cols
                val = Text(f"{random.uniform(0,1):.1f}", font_size=14, color=YELLOW)
                row.add(val)
            row.arrange(RIGHT, buff=0.2)
            matrix_vals.add(row)
        matrix_vals.arrange(DOWN, buff=0.2)
        matrix_box = Rectangle(height=2.5, width=2.0, color=YELLOW, stroke_width=2)
        matrix_group = VGroup(matrix_box, matrix_vals).move_to(UP * 1.5) # Positioned high center
        matrix_label = Text("Context Matrix", font_size=20, color=YELLOW).next_to(matrix_box, UP, buff=0.1)
        # Initial Animation: Fade in structures
        self.play(
            LaggedStart(
                FadeIn(encoder_stack, shift=UP),
                FadeIn(decoder_stack, shift=UP),
                Write(encoder_label),
                Write(decoder_label),
                lag_ratio=0.1
            ),
            run_time=2.0
        )
        # 3. ANIMATION: Input Vectors Flowing Up
        # Create 3 input tokens
        input_tokens = VGroup(*[
            Square(side_length=0.4, fill_color=WHITE, fill_opacity=0.8, stroke_width=0)
            for _ in range(3)
        ]).arrange(RIGHT, buff=0.2).next_to(encoder_stack, DOWN, buff=0.5)
        input_text = Text("Inputs", font_size=20).next_to(input_tokens, DOWN)
        self.play(FadeIn(input_tokens), Write(input_text), run_time=1.0)
        # Move inputs up through the encoder
        # We simulate processing by moving them up and fading them into the matrix position
        self.play(
            input_tokens.animate.move_to(encoder_stack.get_center()),
            run_time=1.5
        )
        # Transform Inputs -> Context Matrix
        # The inputs "burst" out of the top of the encoder into the center
        self.play(
            ReplacementTransform(input_tokens, matrix_group),
            FadeIn(matrix_label),
            run_time=1.5
        )
        # 4. ANIMATION: Cross-Attention Connection
        # Sweeping yellow lines from Matrix to Decoder
        connections = VGroup()
        for rect in decoder_stack:
            line = Line(
                start=matrix_box.get_right(),
                end=rect.get_left(),
                stroke_color=YELLOW,
                stroke_width=1,
                stroke_opacity=0.6
            )
            connections.add(line)
        self.play(
            Create(connections, lag_ratio=0.1),
            matrix_box.animate.set_fill(YELLOW, opacity=0.1), # Glow effect
            run_time=1.5
        )
        self.play(FadeOut(connections), matrix_box.animate.set_fill(opacity=0), run_time=0.5)
        # 5. ANIMATION: Decoder Autoregression Loop
        # Generate 2 tokens sequentially
        output_start_point = decoder_stack.get_top() + UP * 0.2
        loop_entry_point = decoder_stack.get_bottom() + DOWN * 0.2
        # Token 1 Generation
        out_token_1 = Square(side_length=0.4, fill_color=RED, fill_opacity=1, stroke_width=0)
        out_token_1.move_to(output_start_point)
        out_label_1 = Text("T1", font_size=16, color=WHITE).move_to(out_token_1)
        token_grp_1 = VGroup(out_token_1, out_label_1)
        # Emerge
        self.play(
            FadeIn(token_grp_1, shift=UP),
            # Highlight decoder active
            decoder_stack.animate.set_color(TEAL_A),
            run_time=1.0
        )
        self.play(decoder_stack.animate.set_color(TEAL), run_time=0.5)
        # The Loop Path (Curved arrow from top back to bottom)
        loop_path = CubicBezier(
            output_start_point,
            output_start_point + RIGHT * 2,
            loop_entry_point + RIGHT * 2,
            loop_entry_point
        )
        # Move T1 back into bottom
        self.play(
            MoveAlongPath(token_grp_1, loop_path),
            run_time=2.0,
            rate_func=smooth
        )
        # Token 1 enters bottom, Token 2 is generated
        # Just fade out T1 as it enters, imply it's now context
        self.play(FadeOut(token_grp_1, shift=UP), run_time=0.5)
        # Token 2 Generation
        out_token_2 = Square(side_length=0.4, fill_color=RED, fill_opacity=1, stroke_width=0)
        out_token_2.move_to(output_start_point)
        out_label_2 = Text("T2", font_size=16, color=WHITE).move_to(out_token_2)
        token_grp_2 = VGroup(out_token_2, out_label_2)
        self.play(
            FadeIn(token_grp_2, shift=UP),
            decoder_stack.animate.set_stroke(color=YELLOW, width=4), # Flash effect
            run_time=1.0
        )
        # Final ease out
        self.play(
            decoder_stack.animate.set_stroke(color=TEAL_E, width=2),
            FadeOut(token_grp_2, shift=UP),
            run_time=1.4
        )
        
        # Dynamic Duration Hold
        # We wait for the specific audio duration passed by the engine
        self.wait(14.968)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
