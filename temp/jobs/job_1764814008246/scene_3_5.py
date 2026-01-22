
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
    from manim_ml.neural_network import NeuralNetwork, FeedForwardLayer
except ImportError:
    pass

class MyScene(MovingCameraScene):
    def construct(self):
        # NO HEADER - Handled by UI
        
        # Main Content
        # Create the high-level Encoder and Decoder stacks
        # Representing layers as blocks within a stack
        block_height = 0.4
        block_width = 1.8
        num_layers = 4
        # Encoder Stack (Left)
        encoder_blocks = VGroup(*[
            Rectangle(height=block_height, width=block_width, color=BLUE, fill_opacity=0.6)
            for _ in range(num_layers)
        ]).arrange(UP, buff=0.05)
        encoder_frame = Rectangle(
            height=encoder_blocks.height + 0.2, 
            width=encoder_blocks.width + 0.2, 
            color=BLUE_E, 
            stroke_width=4
        ).move_to(encoder_blocks)
        encoder_label = Text("Encoder", font_size=24, color=BLUE).next_to(encoder_frame, UP)
        encoder_group = VGroup(encoder_frame, encoder_blocks, encoder_label).move_to(LEFT * 3)
        # Decoder Stack (Right)
        decoder_blocks = VGroup(*[
            Rectangle(height=block_height, width=block_width, color=TEAL, fill_opacity=0.6)
            for _ in range(num_layers)
        ]).arrange(UP, buff=0.05)
        decoder_frame = Rectangle(
            height=decoder_blocks.height + 0.2, 
            width=decoder_blocks.width + 0.2, 
            color=TEAL_E, 
            stroke_width=4
        ).move_to(decoder_blocks)
        decoder_label = Text("Decoder", font_size=24, color=TEAL).next_to(decoder_frame, UP)
        decoder_group = VGroup(decoder_frame, decoder_blocks, decoder_label).move_to(RIGHT * 3)
        # Connection Arrow
        connection = Arrow(encoder_frame.get_right(), decoder_frame.get_left(), color=WHITE, buff=0.1)
        # Full Model Group
        model_group = VGroup(encoder_group, decoder_group, connection)
        # 1. Setup Scene (0.0s - 2.0s)
        self.play(FadeIn(model_group), run_time=1.5)
        self.wait(0.5)
        # 2. Visualize Recurrence (The "Old Way") (2.0s - 5.0s)
        # Create a chain icon to represent recurrence
        link1 = RoundedRectangle(corner_radius=0.2, height=0.4, width=0.8, color=GREY).set_stroke(width=3)
        link2 = RoundedRectangle(corner_radius=0.2, height=0.4, width=0.8, color=GREY).set_stroke(width=3).move_to(link1.get_right() + LEFT*0.2)
        link3 = RoundedRectangle(corner_radius=0.2, height=0.4, width=0.8, color=GREY).set_stroke(width=3).move_to(link2.get_right() + LEFT*0.2)
        chain_icon = VGroup(link1, link2, link3).move_to(UP * 2.5)
        recurrence_text = Text("Recurrence", font_size=32, color=GREY).next_to(chain_icon, UP, buff=0.1)
        recurrence_group = VGroup(chain_icon, recurrence_text)
        self.play(FadeIn(recurrence_group, shift=DOWN), run_time=1.0)
        # Cross out recurrence
        cross = Cross(recurrence_group, color=RED, stroke_width=6)
        no_rec_text = Text("No Recurrence", font_size=32, color=RED).move_to(recurrence_text)
        self.play(Create(cross), run_time=0.5)
        self.play(
            FadeOut(recurrence_group), 
            FadeOut(cross),
            FadeIn(no_rec_text, shift=DOWN),
            run_time=1.0
        )
        self.wait(0.5)
        # 3. Parallel Processing (5.0s - 8.5s)
        # Show inputs entering simultaneously (Parallelism)
        # Create multiple small arrows entering the bottom of encoder
        input_arrows = VGroup(*[
            Arrow(start=DOWN, end=UP, color=YELLOW, buff=0).scale(0.4) 
            for _ in range(4)
        ]).arrange(RIGHT, buff=0.3).next_to(encoder_frame, DOWN, buff=0.2)
        # Animate arrows appearing together (Parallel)
        self.play(
            FadeIn(input_arrows, shift=UP),
            model_group.animate.set_color(YELLOW), # Flash the model
            run_time=1.0
        )
        # Return color to normal but keep a glow effect (stroke width)
        self.play(
            model_group.animate.set_color(WHITE),
            encoder_blocks.animate.set_color(BLUE),
            decoder_blocks.animate.set_color(TEAL),
            encoder_frame.animate.set_stroke(color=YELLOW, width=6, opacity=0.8),
            decoder_frame.animate.set_stroke(color=YELLOW, width=6, opacity=0.8),
            run_time=1.0
        )
        # 4. Final Text Conclusions (8.5s - 11.5s)
        parallel_text = Text("Parallelizable", font_size=42, color=YELLOW).move_to(DOWN * 2)
        faster_text = Text("Faster Training", font_size=36, color=GREEN).next_to(parallel_text, DOWN)
        # Clean up "No recurrence" to make space if needed, or just place below
        self.play(
            ReplacementTransform(no_rec_text, parallel_text),
            run_time=1.0
        )
        self.play(Write(faster_text), run_time=1.0)
        # Pulse the parallel text to emphasize
        self.play(Indicate(parallel_text, scale_factor=1.2), run_time=1.0)
        self.wait(0.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 11.516
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
