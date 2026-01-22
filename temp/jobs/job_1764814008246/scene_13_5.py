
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
        # Create the main objects
        # Residual stream line at the top
        residual_line = Line(start=LEFT * 6, end=RIGHT * 6, color=GREY, stroke_width=4)
        residual_line.to_edge(UP, buff=1.0)
        residual_label = Text("Residual Stream", font_size=20, color=GREY).next_to(residual_line, UP, buff=0.1)
        # Linear Layer 2 (The Compressor)
        layer_box = Rectangle(width=5, height=2, color=TEAL, fill_color=TEAL, fill_opacity=0.2)
        layer_label = Text("Linear Layer 2", font_size=28, color=TEAL).move_to(layer_box.get_center())
        linear_layer = VGroup(layer_box, layer_label)
        linear_layer.move_to(ORIGIN)
        # Input Vector (Wide, Activated) - Represents 2048 dimension
        in_vec_rect = Rectangle(width=5, height=0.4, color=YELLOW, fill_color=YELLOW, fill_opacity=0.8)
        in_vec_label = Text("Activated Vector", font_size=20, color=BLACK).move_to(in_vec_rect.get_center())
        input_vector = VGroup(in_vec_rect, in_vec_label)
        input_vector.next_to(linear_layer, DOWN, buff=1.5)
        # Dimension labels
        dim_in_text = Text("Width: 2048", font_size=24, color=YELLOW).next_to(input_vector, DOWN, buff=0.2)
        dim_out_text = Text("Width: 512", font_size=24, color=BLUE) # Positioned later
        # Output Vector (Narrow, Projected) - Represents 512 dimension
        out_vec_rect = Rectangle(width=1.5, height=0.4, color=BLUE, fill_color=BLUE, fill_opacity=0.8)
        out_vec_label = Text("Projected", font_size=16, color=WHITE).move_to(out_vec_rect.get_center())
        output_vector = VGroup(out_vec_rect, out_vec_label)
        output_vector.move_to(linear_layer.get_center()) # Starts inside
        # ANIMATION SEQUENCE
        # 1. Setup (2s)
        self.play(
            Create(residual_line),
            Write(residual_label),
            FadeIn(linear_layer),
            run_time=1.5
        )
        self.play(
            FadeIn(input_vector),
            Write(dim_in_text),
            run_time=1.0
        )
        # 2. Enter the Matrix (2s)
        # "Finally, the second linear transformation projects this wide, activated vector..."
        self.play(
            input_vector.animate.move_to(linear_layer.get_center()),
            FadeOut(dim_in_text),
            run_time=1.5
        )
        # 3. Compression / Projection (3s)
        # "...back down to the original model dimension."
        # Flash the layer to indicate processing
        self.play(
            linear_layer.animate.set_fill(opacity=0.4),
            run_time=0.5
        )
        self.play(
            linear_layer.animate.set_fill(opacity=0.2),
            ReplacementTransform(input_vector, output_vector),
            run_time=1.5
        )
        # Show the new dimension
        dim_out_text.next_to(output_vector, RIGHT, buff=0.5)
        self.play(Write(dim_out_text), run_time=1.0)
        # 4. Move to Residual (3s)
        # "This compresses the processed information..."
        self.play(
            output_vector.animate.next_to(residual_line, DOWN, buff=0.2),
            dim_out_text.animate.next_to(residual_line, DOWN, buff=0.2).shift(RIGHT * 2),
            run_time=2.0
        )
        # 5. Merge and Finish (2.8s)
        # "...making it ready for the next layer in the stack."
        # The vector merges into the stream (fade out vector, flash stream)
        self.play(
            FadeOut(output_vector),
            FadeOut(dim_out_text),
            residual_line.animate.set_color(BLUE),
            run_time=1.0
        )
        self.play(
            residual_line.animate.set_color(GREY),
            FadeOut(linear_layer),
            run_time=1.8
        )
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 13.82
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
