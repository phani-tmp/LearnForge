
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
        # Define the central attention block
        attn_block = Rectangle(width=5.0, height=3.0, color=BLUE, fill_opacity=0.2)
        attn_text = Text("Encoder-Decoder\nAttention", font_size=32, color=BLUE).move_to(attn_block)
        attn_group = VGroup(attn_block, attn_text)
        # Define the Encoder Output block (positioned to the left)
        enc_block = Rectangle(width=2.5, height=5.0, color=GREEN, fill_opacity=0.2).to_edge(LEFT, buff=1.0)
        enc_text = Text("Encoder\nOutput", font_size=28, color=GREEN).move_to(enc_block)
        enc_group = VGroup(enc_block, enc_text)
        # Define Queries (Q) Arrow and Label
        # Originates from below (representing previous decoder layer)
        q_start = attn_block.get_bottom() + DOWN * 2.5
        q_end = attn_block.get_bottom()
        q_arrow = Arrow(start=q_start, end=q_end, color=YELLOW, buff=0.0, stroke_width=5)
        q_label = Text("Q (Queries)", font_size=24, color=YELLOW).next_to(q_arrow, RIGHT, buff=0.2)
        q_group = VGroup(q_arrow, q_label)
        # Define Keys (K) and Values (V) Arrows and Labels
        # Originating from the Encoder block, entering the Attention block from the side
        # K arrow (upper path)
        k_start = enc_block.get_right() + UP * 1.0
        k_end = attn_block.get_left() + UP * 0.8
        k_arrow = Arrow(start=k_start, end=k_end, color=GREEN, buff=0.1, stroke_width=5)
        k_label = Text("K (Keys)", font_size=24, color=GREEN).next_to(k_arrow, UP, buff=0.1)
        # V arrow (lower path)
        v_start = enc_block.get_right() + DOWN * 1.0
        v_end = attn_block.get_left() + DOWN * 0.8
        v_arrow = Arrow(start=v_start, end=v_end, color=GREEN, buff=0.1, stroke_width=5)
        v_label = Text("V (Values)", font_size=24, color=GREEN).next_to(v_arrow, DOWN, buff=0.1)
        kv_group = VGroup(k_arrow, k_label, v_arrow, v_label)
        # Animation Sequence (Total approx 11.348s)
        # 1. Setup: Show the Attention Block and Encoder Memory (3.0s)
        self.play(Create(attn_group), run_time=1.5)
        self.play(FadeIn(enc_group), run_time=1.5)
        # 2. Animate Q (Queries) entering from bottom (2.5s)
        self.play(GrowArrow(q_arrow), Write(q_label), run_time=2.5)
        # 3. Animate K and V entering from Encoder (3.5s)
        self.play(
            GrowArrow(k_arrow),
            Write(k_label),
            GrowArrow(v_arrow),
            Write(v_label),
            run_time=3.5
        )
        # 4. Hold to fill scene duration (~2.348s)
        self.wait(2.348)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 11.348
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
