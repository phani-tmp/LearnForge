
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
        # Scene: SLO 16: Bridging the Gap: How Encoder-Decoder Attention Works - Part 2
        # Planned Duration: ~12.4 seconds
        # 1. Setup Architecture
        # Main Attention Block
        attn_block = Rectangle(width=8.0, height=4.0, color=BLUE, fill_opacity=0.1)
        attn_block.shift(UP * 0.5)
        attn_label = Text("Encoder-Decoder Attention", font_size=32, color=BLUE_A)
        attn_label.move_to(attn_block.get_top() + DOWN * 0.5)
        # Previous Decoder Layer (Source of Queries)
        decoder_layer = Rectangle(width=8.0, height=1.5, color=GREY, fill_opacity=0.1)
        decoder_layer.next_to(attn_block, DOWN, buff=1.0)
        decoder_label = Text("Previous Decoder Layer", font_size=24, color=GREY_B)
        decoder_label.move_to(decoder_layer.get_center() + DOWN * 0.3)
        # Group architecture for easier manipulation (Zoom effect)
        architecture = VGroup(attn_block, attn_label, decoder_layer, decoder_label)
        # 2. Setup Queries (Q)
        # Represented as data blocks originating in the Decoder Layer
        q_objects = VGroup()
        for i in range(3):
            # Create box
            box = Rectangle(width=1.2, height=0.6, color=RED, fill_opacity=0.5)
            # Create label "Q"
            lbl = Text("Q", font_size=24, color=WHITE).move_to(box)
            # Group them
            q_group = VGroup(box, lbl)
            # Position inside decoder layer, centered horizontally
            q_group.move_to(decoder_layer.get_center() + UP * 0.3 + RIGHT * (2.0 * (i - 1)))
            q_objects.add(q_group)
        # 3. Path/Arrows for Queries moving UP
        arrows = VGroup()
        for obj in q_objects:
            start = obj.get_top()
            end = start + UP * 2.0 # Target position inside Attention block
            arrow = Arrow(start, end, color=RED, buff=0.1, stroke_width=4)
            arrows.add(arrow)
        # Labels for the stream
        stream_label = Text("Queries (Q)", font_size=28, color=RED)
        stream_label.next_to(arrows, RIGHT, buff=0.5).shift(UP * 0.5)
        meaning_label = Text("Target Sequence", font_size=24, color=RED_B)
        meaning_label.next_to(stream_label, DOWN, buff=0.2)
        # --- ANIMATION SEQUENCE ---
        # 0.0s - 3.0s: Zoom into the block
        # Start slightly smaller and fade in
        architecture.scale(0.8)
        self.play(
            FadeIn(architecture),
            run_time=1.5
        )
        # Zoom in effect
        self.play(
            architecture.animate.scale(1.25),
            run_time=1.5
        )
        # 3.0s - 6.0s: Show Queries appearing and moving up
        # "The Queries come from the previous Decoder layer..."
        self.play(FadeIn(q_objects, shift=UP * 0.2), run_time=1.0)
        # Animate movement from Decoder to Attention
        # We move the q_objects UP and create the arrows simultaneously
        self.play(
            q_objects.animate.shift(UP * 2.0),
            Create(arrows),
            run_time=2.0
        )
        # 6.0s - 9.0s: Labeling
        # "...representing what we are currently trying to say."
        self.play(
            Write(stream_label),
            run_time=1.5
        )
        self.play(
            FadeIn(meaning_label, shift=LEFT * 0.5),
            run_time=1.5
        )
        # 9.0s - 12.4s: Emphasis and Hold
        # Emphasize the Q blocks inside the attention block (Pulse effect)
        self.play(
            q_objects.animate.set_color(RED_A).scale(1.1),
            run_time=1.0
        )
        self.play(
            q_objects.animate.set_color(RED).scale(1/1.1),
            run_time=1.0
        )
        self.wait(1.4)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 12.404
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
