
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
        # 1. Setup Objects
        # Define the middle attention block (Cross Attention)
        cross_attn_rect = Rectangle(width=5.0, height=2.0, color=BLUE, fill_opacity=0.2)
        cross_attn_text = Text("Cross Attention", font_size=32).move_to(cross_attn_rect)
        cross_attn_group = VGroup(cross_attn_rect, cross_attn_text).shift(DOWN * 0.5)
        # Define the Add & Norm block (Initially invisible)
        # Positioned above the Cross Attention block
        add_norm_rect = Rectangle(width=5.0, height=1.2, color=YELLOW, fill_opacity=0.2)
        add_norm_rect.next_to(cross_attn_rect, UP, buff=1.0)
        add_norm_text = Text("Add & Norm", font_size=32).move_to(add_norm_rect)
        add_norm_group = VGroup(add_norm_rect, add_norm_text)
        # Define the main flow arrow (from Attn to Add & Norm)
        main_flow_arrow = Arrow(
            start=cross_attn_rect.get_top(),
            end=add_norm_rect.get_bottom(),
            buff=0,
            color=GREY,
            stroke_width=3
        )
        # Define the Residual Connection (Curved Arrow)
        # Starts below Cross Attn, curves widely around the right side, points to Add & Norm
        residual_start = cross_attn_rect.get_bottom() + DOWN * 0.5
        residual_end = add_norm_rect.get_bottom() # Target the bottom of the Add & Norm block
        # Using a large angle to create a wide arc that bypasses the Cross Attention block
        residual_arrow = CurvedArrow(
            start_point=residual_start,
            end_point=residual_end,
            angle=-TAU/1.8, # Negative angle curves to the right
            color=GREEN,
            stroke_width=4,
            tip_length=0.25
        )
        # Input line visualization (feeding into the system)
        input_line = Line(
            start=residual_start + DOWN * 0.5,
            end=cross_attn_rect.get_bottom(),
            color=GREY,
            stroke_width=3
        )
        # 2. Animation Sequence
        # Step 1: Establish context (Cross Attention block)
        self.play(
            FadeIn(cross_attn_group),
            Create(input_line),
            run_time=1.5
        )
        self.wait(0.5)
        # Narration: "Finally, just like the other layers, we wrap this mechanism with a residual connection..."
        # Step 2: Animate the residual arrow curving around
        self.play(
            Create(residual_arrow),
            run_time=3.0
        )
        # Narration: "...and layer normalization."
        # Step 3: Reveal the Add & Norm block and the internal connection
        self.play(
            FadeIn(add_norm_group),
            Create(main_flow_arrow),
            run_time=2.0
        )
        # Narration: "This ensures the decoder can integrate information from the encoder without losing stability."
        # Step 4: Highlight the Add & Norm block to emphasize stability
        self.play(
            add_norm_rect.animate.set_stroke(width=8, opacity=1),
            run_time=1.0
        )
        self.play(
            add_norm_rect.animate.set_stroke(width=4, opacity=1),
            run_time=1.0
        )
        # Hold for the remaining duration to match approx 12.62s total
        self.wait(3.6)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 12.62
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
