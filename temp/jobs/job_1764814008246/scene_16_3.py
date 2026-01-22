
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
        # 1. Setup Objects representing the architecture
        # Encoder Stack (Left side) - representing the "Memory"
        encoder_blocks = VGroup(*[
            Rectangle(height=1, width=2.5, color=BLUE, fill_opacity=0.3)
            for _ in range(3)
        ]).arrange(UP, buff=0.1).move_to(LEFT * 4 + DOWN * 0.5)
        encoder_label = Text("Encoder Stack", font_size=24, color=BLUE).next_to(encoder_blocks, DOWN)
        encoder_group = VGroup(encoder_blocks, encoder_label)
        # Attention Block (Right side)
        att_block = Rectangle(height=2.5, width=3.5, color=WHITE).move_to(RIGHT * 2 + DOWN * 0.5)
        att_label = Text("Encoder-Decoder\nAttention", font_size=24).move_to(att_block.get_center())
        att_group = VGroup(att_block, att_label)
        # 2. Define Paths for Keys (K) and Values (V)
        # They exit the top of the encoder and enter the top of the attention block
        start_point = encoder_blocks.get_top()
        end_point_k = att_block.get_top() + LEFT * 0.8
        end_point_v = att_block.get_top() + RIGHT * 0.8
        # Create path lines (using Lines for geometric clean look)
        # Path goes UP, then RIGHT, then DOWN
        corner_y = 2.5 # Height of the connecting lines
        path_k_lines = VGroup(
            Line(start_point + LEFT*0.2, [start_point[0]-0.2, corner_y, 0], color=BLUE_A),
            Line([start_point[0]-0.2, corner_y, 0], [end_point_k[0], corner_y, 0], color=BLUE_A),
            Arrow([end_point_k[0], corner_y, 0], end_point_k, color=BLUE_A, buff=0)
        )
        path_v_lines = VGroup(
            Line(start_point + RIGHT*0.2, [start_point[0]+0.2, corner_y-0.2, 0], color=BLUE),
            Line([start_point[0]+0.2, corner_y-0.2, 0], [end_point_v[0], corner_y-0.2, 0], color=BLUE),
            Arrow([end_point_v[0], corner_y-0.2, 0], end_point_v, color=BLUE, buff=0)
        )
        # Labels for the streams
        label_k = Text("Keys (K)", font_size=20, color=BLUE_A).next_to(path_k_lines[1], UP, buff=0.1)
        label_v = Text("Values (V)", font_size=20, color=BLUE).next_to(path_v_lines[1], DOWN, buff=0.1)
        # Data Packets (Dots representing information flow)
        packet_k = Dot(color=BLUE_A).scale(1.2)
        packet_v = Dot(color=BLUE).scale(1.2)
        # 3. Animation Sequence
        # Scene Start: Introduce Encoder and Attention Block
        self.play(
            FadeIn(encoder_group, shift=UP),
            Create(att_group),
            run_time=1.5
        )
        # Narration: "Crucially, the Keys and Values are imported from the very top of the Encoder stack."
        # Action: Draw the connection lines
        self.play(
            Create(path_k_lines),
            Create(path_v_lines),
            run_time=2.0
        )
        self.play(
            Write(label_k),
            Write(label_v),
            run_time=1.0
        )
        # Narration: "This represents the memory of the original input sentence..."
        # Action: Pulse the encoder and send data packets along the lines
        self.play(
            encoder_blocks.animate.set_color(BLUE_A).set_fill(opacity=0.6),
            run_time=1.0
        )
        # Animate packets flowing from Encoder to Attention
        # We define a custom path function for the MoveAlongPath
        path_k_trace = VMobject()
        path_k_trace.set_points_as_corners([
            path_k_lines[0].get_start(), 
            path_k_lines[0].get_end(), 
            path_k_lines[1].get_end(), 
            path_k_lines[2].get_end()
        ])
        path_v_trace = VMobject()
        path_v_trace.set_points_as_corners([
            path_v_lines[0].get_start(), 
            path_v_lines[0].get_end(), 
            path_v_lines[1].get_end(), 
            path_v_lines[2].get_end()
        ])
        self.play(
            MoveAlongPath(packet_k, path_k_trace),
            MoveAlongPath(packet_v, path_v_trace),
            encoder_blocks.animate.set_color(BLUE).set_fill(opacity=0.3), # Return to normal
            run_time=3.0,
            rate_func=linear
        )
        # Final emphasis: The Attention block lights up as it receives the data
        self.play(
            att_block.animate.set_stroke(color=BLUE, width=6),
            FadeOut(packet_k),
            FadeOut(packet_v),
            run_time=1.0
        )
        self.wait(1.2)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 10.7
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
