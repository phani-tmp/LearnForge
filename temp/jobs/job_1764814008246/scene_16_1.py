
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
        # Colors
        encoder_color = BLUE
        decoder_color = TEAL
        highlight_color = YELLOW
        text_color = WHITE
        # 1. Create Encoder Stack (Left)
        encoder_box = Rectangle(height=6, width=3.5, color=encoder_color, fill_opacity=0.15)
        encoder_box.move_to(LEFT * 3.5)
        encoder_label = Text("Encoder", font_size=36, color=encoder_color).next_to(encoder_box, UP)
        # Abstract lines inside Encoder to suggest layers
        enc_lines = VGroup(*[
            Line(
                encoder_box.get_left() + RIGHT * 0.3 + UP * i, 
                encoder_box.get_right() + LEFT * 0.3 + UP * i, 
                color=encoder_color, 
                stroke_opacity=0.4
            )
            for i in [-2, -1, 0, 1, 2]
        ])
        encoder_group = VGroup(encoder_box, encoder_label, enc_lines)
        # 2. Create Decoder Stack (Right)
        decoder_box = Rectangle(height=6, width=3.5, color=decoder_color, fill_opacity=0.15)
        decoder_box.move_to(RIGHT * 3.5)
        decoder_label = Text("Decoder", font_size=36, color=decoder_color).next_to(decoder_box, UP)
        # Decoder Sub-layers
        layer_width = 2.9
        layer_height = 1.2
        # Bottom: Masked Self-Attention
        msa_layer = Rectangle(height=layer_height, width=layer_width, color=decoder_color, stroke_opacity=0.6)
        msa_layer.move_to(decoder_box.get_center() + DOWN * 1.8)
        msa_text = Text("Masked\nSelf-Attn", font_size=20, color=decoder_color).move_to(msa_layer)
        # Middle: Encoder-Decoder Attention (Target Layer)
        # Initially dimmed
        eda_layer = Rectangle(height=layer_height, width=layer_width, color=GREY, stroke_opacity=0.6)
        eda_layer.move_to(decoder_box.get_center())
        eda_text = Text("Encoder-Decoder\nAttention", font_size=20, color=GREY).move_to(eda_layer)
        # Top: Feed Forward
        ff_layer = Rectangle(height=layer_height, width=layer_width, color=decoder_color, stroke_opacity=0.6)
        ff_layer.move_to(decoder_box.get_center() + UP * 1.8)
        ff_text = Text("Feed Forward", font_size=20, color=decoder_color).move_to(ff_layer)
        decoder_internals = VGroup(msa_layer, msa_text, eda_layer, eda_text, ff_layer, ff_text)
        decoder_group = VGroup(decoder_box, decoder_label, decoder_internals)
        # 3. The Bridge Lines (Connection)
        bridge_lines = VGroup()
        for i in range(5):
            # Start distributed along the top half of the Encoder's right edge
            start_point = encoder_box.get_right() + UP * (1.5 - i * 0.6)
            # End converging on the left edge of the Encoder-Decoder Attention layer
            end_point = eda_layer.get_left() + UP * (0.6 - i * 0.3)
            # Bezier control points for a smooth S-curve across the gap
            c1 = start_point + RIGHT * 2.5
            c2 = end_point + LEFT * 2.5
            curve = CubicBezier(start_point, c1, c2, end_point, color=highlight_color, stroke_width=2, stroke_opacity=0.0)
            bridge_lines.add(curve)
        # Animation Sequence
        # Phase 1: Intro Stacks (0s - 2s)
        self.play(
            FadeIn(encoder_group, shift=RIGHT * 0.5),
            FadeIn(decoder_group, shift=LEFT * 0.5),
            run_time=2
        )
        # Phase 2: Highlight the EDA Layer (2s - 5s)
        # "This happens in the Encoder-Decoder Attention layer..."
        self.play(
            eda_layer.animate.set_color(highlight_color).set_stroke(opacity=1, width=4).set_fill(highlight_color, opacity=0.1),
            eda_text.animate.set_color(highlight_color),
            run_time=2
        )
        self.wait(1)
        # Phase 3: Build the Bridge (5s - 7s)
        # "Needs a bridge..."
        # Fade in the path lines
        self.play(
            bridge_lines.animate.set_stroke(opacity=0.5),
            run_time=2
        )
        # Phase 4: Data Flow (7s - 10s)
        # Visualize information passing
        packets = VGroup()
        for curve in bridge_lines:
            dot = Dot(radius=0.08, color=highlight_color)
            dot.move_to(curve.get_start())
            packets.add(dot)
        self.add(packets)
        self.play(
            *[
                MoveAlongPath(packet, curve, rate_func=linear)
                for packet, curve in zip(packets, bridge_lines)
            ],
            run_time=3
        )
        self.remove(packets)
        # Phase 5: Reception/Conclusion (10s - 12.428s)
        # Layer flashes to indicate processing
        self.play(
            Indicate(eda_layer, color=WHITE, scale_factor=1.05),
            run_time=1.5
        )
        self.wait(0.928)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 12.428
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
