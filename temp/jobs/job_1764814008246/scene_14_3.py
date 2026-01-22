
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
        # Setup the scene components
        # 1. Architecture Setup
        encoder_col = VGroup()
        for i in range(6):
            rect = Rectangle(height=0.5, width=2.0, color=BLUE, fill_opacity=0.5)
            rect.move_to(LEFT * 4 + DOWN * 1.5 + UP * i * 0.6)
            encoder_col.add(rect)
        decoder_col = VGroup()
        for i in range(6):
            # Distinguish the middle layer (index 3) slightly to represent the focus layer
            color = GREEN if i != 3 else TEAL
            rect = Rectangle(height=0.5, width=2.0, color=color, fill_opacity=0.5)
            rect.move_to(RIGHT * 4 + DOWN * 1.5 + UP * i * 0.6)
            decoder_col.add(rect)
        enc_label = Text("Encoder Stack", font_size=24, color=BLUE).next_to(encoder_col, UP)
        dec_label = Text("Decoder Stack", font_size=24, color=GREEN).next_to(decoder_col, UP)
        architecture = VGroup(encoder_col, decoder_col, enc_label, dec_label)
        # 2. Connection Visualization
        # The output of the encoder comes from the top
        enc_output_point = encoder_col[-1].get_top()
        # The input to the decoder's cross attention is the middle layer (index 3)
        dec_input_layer = decoder_col[3]
        dec_input_point = dec_input_layer.get_left()
        # Create a bundle of lines flowing from Encoder Top to Decoder Middle
        connections = VGroup()
        for i in range(5):
            start = enc_output_point + LEFT * (i * 0.2 - 0.4)
            end = dec_input_point + UP * (i * 0.1 - 0.2)
            # Control points for a smooth curve
            p1 = start + UP * 2
            p2 = end + LEFT * 2
            line = CubicBezier(start, p1, p2, end, color=YELLOW_E)
            connections.add(line)
        # 3. The "Scan" / Attention Visualization
        # Lines connecting the specific decoder layer to ALL encoder layers
        attention_lines = VGroup()
        for enc_layer in encoder_col:
            line = Line(
                start=dec_input_layer.get_left(),
                end=enc_layer.get_right(),
                stroke_width=1,
                color=YELLOW
            )
            attention_lines.add(line)
        # ANIMATION SEQUENCE (Total approx 13s)
        # 0.0s - 3.0s: Intro Architecture
        self.play(
            FadeIn(architecture, shift=UP),
            run_time=2.0
        )
        self.wait(1.0)
        # 3.0s - 7.0s: Flow from Encoder to Decoder ("Multi-head attention over output")
        # Highlight the specific decoder layer
        self.play(
            dec_input_layer.animate.set_color(YELLOW).set_stroke(width=5),
            Create(connections, lag_ratio=0.1),
            run_time=3.0
        )
        self.play(
            connections.animate.set_color(YELLOW_A),
            run_time=1.0
        )
        # 7.0s - 11.0s: The Scan ("Attend to all positions")
        # Show lines fanning out from the decoder layer to the whole encoder stack
        self.play(
            Create(attention_lines, lag_ratio=0.1),
            run_time=2.0
        )
        # Pulse the encoder stack to show it is being "read"
        self.play(
            encoder_col.animate.set_color(YELLOW).set_opacity(0.8),
            run_time=1.0
        )
        self.play(
            encoder_col.animate.set_color(BLUE).set_opacity(0.5),
            FadeOut(attention_lines),
            run_time=1.0
        )
        # 11.0s - 13.0s: Bridging concept
        # Make the connection glow one last time
        bridge_text = Text("Source-Target Bridge", font_size=32, color=YELLOW)
        bridge_text.move_to(UP * 2.5)
        self.play(
            Write(bridge_text),
            Indicate(connections, color=WHITE),
            run_time=2.0
        )
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 12.98
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
