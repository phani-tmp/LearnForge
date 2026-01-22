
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
        self.camera.background_color = WHITE
        # Define colors based on the visual plan
        # Using standard Manim constants. ORANGE is used for Decoder as requested.
        ENC_COLOR = BLUE
        DEC_COLOR = ORANGE
        ARROW_COLOR = GREY
        # Create the Encoder Box (Left)
        encoder_box = Rectangle(height=6.0, width=4.0, color=ENC_COLOR, fill_opacity=0.1)
        encoder_box.move_to(LEFT * 3.5)
        encoder_text = Text("ENCODER", font_size=42, color=ENC_COLOR, weight="BOLD")
        encoder_text.move_to(encoder_box.get_center())
        encoder_group = VGroup(encoder_box, encoder_text)
        # Create the Decoder Box (Right)
        decoder_box = Rectangle(height=6.0, width=4.0, color=DEC_COLOR, fill_opacity=0.1)
        decoder_box.move_to(RIGHT * 3.5)
        decoder_text = Text("DECODER", font_size=42, color=DEC_COLOR, weight="BOLD")
        decoder_text.move_to(decoder_box.get_center())
        decoder_group = VGroup(decoder_box, decoder_text)
        # Create the Data Flow Arrow
        flow_arrow = Arrow(
            start=encoder_box.get_right(), 
            end=decoder_box.get_left(), 
            color=ARROW_COLOR, 
            buff=0.2, 
            stroke_width=6,
            max_tip_length_to_length_ratio=0.2
        )
        # Animation Sequence
        # 1. Setup / Intro (0s - 0.5s)
        self.wait(0.5)
        # 2. "At its highest level..." - Show the structure (0.5s - 3.0s)
        self.play(
            Create(encoder_box),
            Create(decoder_box),
            run_time=1.5
        )
        self.play(
            Write(encoder_text),
            Write(decoder_text),
            run_time=1.0
        )
        # 3. "On the left side, we have the encoding component..." (3.0s - 5.5s)
        # Highlight Encoder
        self.play(
            encoder_box.animate.set_fill(ENC_COLOR, opacity=0.3).set_stroke(width=8),
            run_time=1.5
        )
        self.wait(0.5)
        # 4. "...and on the right, the decoding component." (5.5s - 8.0s)
        # Reset Encoder, Highlight Decoder
        self.play(
            encoder_box.animate.set_fill(ENC_COLOR, opacity=0.1).set_stroke(width=4),
            decoder_box.animate.set_fill(DEC_COLOR, opacity=0.3).set_stroke(width=8),
            run_time=1.5
        )
        # 5. Show flow and settle (8.0s - 11.228s)
        self.play(
            GrowArrow(flow_arrow),
            decoder_box.animate.set_fill(DEC_COLOR, opacity=0.1).set_stroke(width=4),
            run_time=1.5
        )
        # Fill remaining time
        self.wait(1.728)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 11.228
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
