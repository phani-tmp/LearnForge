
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
        # --- SETUP & ASSETS ---
        # 1. Context: Encoder Stack (Left side, dimmed/static for context)
        # We create this to visually balance the scene, as per the stack structure concept.
        encoder_rects = [
            Rectangle(height=0.8, width=2.5, color=BLUE, fill_opacity=0.2)
            for _ in range(6)
        ]
        encoder_stack = VGroup(*encoder_rects).arrange(UP, buff=0.1)
        encoder_stack.to_edge(LEFT, buff=2)
        encoder_label = Text("ENCODER", font_size=24, color=BLUE).next_to(encoder_stack, UP)
        # 2. Initial Decoder State: A single large block
        # Height calculated to match the final stack: (6 * 0.8) + (5 * 0.1) = 5.3
        decoder_box = Rectangle(height=5.3, width=2.5, color=ORANGE, fill_opacity=0.5)
        decoder_box.to_edge(RIGHT, buff=2)
        decoder_text = Text("DECODER", font_size=32, color=WHITE).move_to(decoder_box.get_center())
        decoder_initial_group = VGroup(decoder_box, decoder_text)
        # 3. Final Decoder State: Stack of 6 layers
        decoder_layers = VGroup()
        for _ in range(6):
            # Base layer rectangle
            layer_rect = Rectangle(height=0.8, width=2.5, color=ORANGE, fill_opacity=0.5)
            # Visual distinction: Hints at Masked Attention / Internal structure
            # We add two thin internal lines to distinguish it from a simple block
            # This represents the sub-layers (Masked Self-Attn, Encoder-Decoder Attn, FFN)
            sep_line_1 = Line(
                start=layer_rect.get_left() + RIGHT * 0.2, 
                end=layer_rect.get_right() + LEFT * 0.2, 
                color=WHITE, 
                stroke_width=1,
                stroke_opacity=0.6
            ).shift(UP * 0.15)
            sep_line_2 = Line(
                start=layer_rect.get_left() + RIGHT * 0.2, 
                end=layer_rect.get_right() + LEFT * 0.2, 
                color=WHITE, 
                stroke_width=1,
                stroke_opacity=0.6
            ).shift(DOWN * 0.15)
            layer_group = VGroup(layer_rect, sep_line_1, sep_line_2)
            decoder_layers.add(layer_group)
        decoder_layers.arrange(UP, buff=0.1)
        decoder_layers.move_to(decoder_box.get_center())
        # 4. Labels
        brace = Brace(decoder_layers, direction=RIGHT, color=WHITE)
        nx_label = Text("Nx = 6", font_size=36).next_to(brace, RIGHT)
        # --- ANIMATION SEQUENCE ---
        # Start with Encoder visible (faded) and Decoder Box appearing
        self.add(encoder_stack, encoder_label)
        self.play(FadeIn(decoder_initial_group), run_time=1)
        # Narration: "Similarly, the decoding component is also a stack of six identical layers."
        # Transform the single block into the stack structure
        self.play(
            ReplacementTransform(decoder_initial_group, decoder_layers),
            run_time=3
        )
        # Narration: "However, these layers are designed to generate the final output sequence, step by step."
        # Visual: Highlight layers from bottom to top to imply sequential processing/generation
        # Using LaggedStart with Indicate to create a flowing upward ripple effect
        self.play(
            LaggedStart(
                *[Indicate(layer, color=YELLOW, scale_factor=1.1) for layer in decoder_layers],
                lag_ratio=0.5
            ),
            run_time=4.5
        )
        # Show the repetition count label
        self.play(
            Create(brace),
            Write(nx_label),
            run_time=1.5
        )
        # Hold final state
        self.wait(1.276)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 11.276
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
