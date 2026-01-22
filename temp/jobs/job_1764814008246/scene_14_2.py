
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
        # 1. VISUAL SETUP
        # Define the main container for the Decoder Layer
        decoder_frame = Rectangle(height=7.0, width=6.0, color=GREY_C, stroke_width=4)
        decoder_label = Text("Decoder Layer", font_size=32).next_to(decoder_frame, UP, buff=0.2)
        # Define the existing sub-layers (Bottom and Top) to establish context
        # Bottom Layer: Masked Self-Attention
        bottom_rect = Rectangle(height=1.2, width=5.0, color=BLUE, fill_opacity=0.2, fill_color=BLUE)
        bottom_text = Text("Masked Self-Attention", font_size=22, color=WHITE)
        bottom_layer = VGroup(bottom_rect, bottom_text)
        bottom_layer.move_to(decoder_frame.get_center() + DOWN * 2.0)
        # Top Layer: Feed Forward
        top_rect = Rectangle(height=1.2, width=5.0, color=BLUE, fill_opacity=0.2, fill_color=BLUE)
        top_text = Text("Feed Forward", font_size=22, color=WHITE)
        top_layer = VGroup(top_rect, top_text)
        top_layer.move_to(decoder_frame.get_center() + UP * 2.0)
        # Define the NEW Middle Layer (The Insertion)
        # Using YELLOW/TEAL to distinguish it from existing layers
        mid_rect = Rectangle(height=1.2, width=5.0, color=YELLOW, fill_opacity=0.2, fill_color=YELLOW)
        mid_text = Text("Multi-Head Attention", font_size=22, color=YELLOW)
        mid_layer = VGroup(mid_rect, mid_text)
        mid_layer.move_to(decoder_frame.get_center())
        # Define Annotation Arrows (Pointing from sides)
        left_arrow = Arrow(start=LEFT * 5.5, end=mid_rect.get_left() + LEFT * 0.2, color=YELLOW)
        right_arrow = Arrow(start=RIGHT * 5.5, end=mid_rect.get_right() + RIGHT * 0.2, color=YELLOW)
        # Define Flow Arrows (Vertical connections)
        flow_arrow_1 = Arrow(start=bottom_rect.get_top(), end=mid_rect.get_bottom(), buff=0.15, color=GREY_B)
        flow_arrow_2 = Arrow(start=mid_rect.get_top(), end=top_rect.get_bottom(), buff=0.15, color=GREY_B)
        # 2. ANIMATION SEQUENCE
        # Time: 0s - 2s
        # Establish the scene: Zoom in/Fade in the Decoder with a gap
        self.play(
            FadeIn(decoder_frame),
            Write(decoder_label),
            FadeIn(bottom_layer),
            FadeIn(top_layer),
            run_time=2.0
        )
        # Time: 2s - 4.5s
        # Narration: "This new middle insertion is a second multi-head attention mechanism."
        # Animate the middle layer appearing in the slot
        self.play(
            FadeIn(mid_layer, shift=UP * 0.5),
            run_time=1.5
        )
        # Emphasize the new block with side arrows
        self.play(
            Create(left_arrow),
            Create(right_arrow),
            run_time=1.0
        )
        # Time: 4.5s - 8.5s
        # Narration: "It sits specifically between the masked self-attention sub-layer..."
        # Highlight the bottom layer
        self.play(
            bottom_rect.animate.set_stroke(color=TEAL, width=8),
            run_time=1.0
        )
        self.wait(0.5)
        # Narration: "...and the final position-wise feed-forward network."
        # Highlight the top layer
        self.play(
            top_rect.animate.set_stroke(color=TEAL, width=8),
            run_time=1.0
        )
        self.wait(0.5)
        # Time: 8.5s - 11.5s
        # Clean up and show the data flow structure
        self.play(
            FadeOut(left_arrow),
            FadeOut(right_arrow),
            bottom_rect.animate.set_stroke(color=BLUE, width=4),
            top_rect.animate.set_stroke(color=BLUE, width=4),
            Create(flow_arrow_1),
            Create(flow_arrow_2),
            run_time=2.0
        )
        # Final pause to complete the timeline
        self.wait(1.0)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 11.492
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
