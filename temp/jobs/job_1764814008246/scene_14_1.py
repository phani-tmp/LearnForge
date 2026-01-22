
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
        # Setup titles for the split screen
        encoder_title = Text("Encoder Block", font_size=36, color=BLUE).move_to(UP * 3 + LEFT * 3.5)
        decoder_title = Text("Decoder Block", font_size=36, color=RED).move_to(UP * 3 + RIGHT * 3.5)
        # ----------------- ENCODER CONSTRUCTION -----------------
        # Define the Encoder structure (Left side)
        enc_box = Rectangle(height=4.5, width=3.5, color=WHITE, stroke_width=2)
        enc_box.next_to(encoder_title, DOWN, buff=0.5)
        # Sub-layers for Encoder
        # Bottom: Self-Attention
        enc_sa_rect = Rectangle(height=1.2, width=3, color=BLUE, fill_opacity=0.3)
        enc_sa_rect.move_to(enc_box.get_center() + DOWN * 1)
        enc_sa_text = Text("Self-Attention", font_size=20).move_to(enc_sa_rect)
        enc_sa_group = VGroup(enc_sa_rect, enc_sa_text)
        # Top: Feed Forward
        enc_ff_rect = Rectangle(height=1.2, width=3, color=GREEN, fill_opacity=0.3)
        enc_ff_rect.move_to(enc_box.get_center() + UP * 1)
        enc_ff_text = Text("Feed Forward", font_size=20).move_to(enc_ff_rect)
        enc_ff_group = VGroup(enc_ff_rect, enc_ff_text)
        encoder_full = VGroup(enc_box, enc_sa_group, enc_ff_group)
        # ----------------- DECODER CONSTRUCTION -----------------
        # Define the Decoder structure (Right side) - Starts identical to Encoder
        dec_box = enc_box.copy()
        dec_box.next_to(decoder_title, DOWN, buff=0.5)
        dec_sa_rect = enc_sa_rect.copy().move_to(dec_box.get_center() + DOWN * 1)
        dec_sa_text = enc_sa_text.copy().move_to(dec_sa_rect)
        dec_sa_group = VGroup(dec_sa_rect, dec_sa_text)
        dec_ff_rect = enc_ff_rect.copy().move_to(dec_box.get_center() + UP * 1)
        dec_ff_text = enc_ff_text.copy().move_to(dec_ff_rect)
        dec_ff_group = VGroup(dec_ff_rect, dec_ff_text)
        decoder_group = VGroup(dec_box, dec_sa_group, dec_ff_group)
        # ----------------- ANIMATION SEQUENCE -----------------
        # 1. Intro: Show titles and basic structures (0s - 4s)
        self.play(
            Write(encoder_title),
            Write(decoder_title),
            run_time=1.5
        )
        self.play(
            Create(encoder_full),
            Create(decoder_group),
            run_time=2.5
        )
        # 2. Focus on Encoder structure (4s - 7s)
        # "While the encoder relies on two sub-layers..."
        self.play(
            enc_sa_rect.animate.set_stroke(width=6),
            enc_ff_rect.animate.set_stroke(width=6),
            run_time=1.0
        )
        self.play(
            enc_sa_rect.animate.set_stroke(width=0),
            enc_ff_rect.animate.set_stroke(width=0),
            run_time=1.0
        )
        # 3. Modify Decoder structure (7s - 13s)
        # "The decoder inserts a third sub-layer into the stack."
        # Define target positions for expansion
        # We stretch the decoder box and move the layers apart
        target_height = 6.5
        target_dec_box = Rectangle(height=target_height, width=3.5, color=WHITE, stroke_width=2)
        target_dec_box.move_to(dec_box.get_top(), aligned_edge=UP) # Keep top aligned to shift down mostly? 
        # Actually let's center it relative to the title to keep it balanced
        target_dec_box.next_to(decoder_title, DOWN, buff=0.5)
        # Calculate new positions within the expanded box
        # Top: Feed Forward (moves UP)
        # Bottom: Self Attention (moves DOWN)
        target_ff_pos = target_dec_box.get_center() + UP * 1.8
        target_sa_pos = target_dec_box.get_center() + DOWN * 1.8
        # Animation: Expand box and separate layers
        self.play(
            Transform(dec_box, target_dec_box),
            dec_ff_group.animate.move_to(target_ff_pos),
            dec_sa_group.animate.move_to(target_sa_pos),
            run_time=2.0
        )
        # Create the new "Empty Slot" / Third Sub-layer
        new_layer_rect = Rectangle(height=1.2, width=3, color=YELLOW, fill_opacity=0.3)
        new_layer_rect.move_to(target_dec_box.get_center()) # Centered between them
        new_layer_text = Text("New Sub-layer", font_size=20, color=YELLOW).move_to(new_layer_rect)
        new_layer_group = VGroup(new_layer_rect, new_layer_text)
        # Reveal the new layer
        self.play(
            FadeIn(new_layer_group, shift=UP),
            run_time=1.5
        )
        # Highlight the difference
        self.play(
            Indicate(new_layer_rect, color=YELLOW, scale_factor=1.1),
            run_time=1.5
        )
        # Hold for final moment
        self.wait(1.0)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 13.196
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
