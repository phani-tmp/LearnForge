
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
        # Setup the concatenated matrix (representing the output from previous step)
        # Consists of 4 distinct colored blocks joined together
        head_colors = [BLUE, GREEN, YELLOW, RED]
        concat_rects = VGroup(*[
            Rectangle(height=2.5, width=0.8, fill_color=c, fill_opacity=0.8, stroke_color=WHITE, stroke_width=2)
            for c in head_colors
        ]).arrange(RIGHT, buff=0)
        concat_label = Text("Concatenated\nHeads", font_size=20).next_to(concat_rects, UP)
        concat_group = VGroup(concat_rects, concat_label)
        concat_group.move_to(LEFT * 4.5)
        # Setup the Linear Projection Layer (W^O)
        linear_box = Rectangle(height=3.5, width=2.5, color=WHITE, stroke_width=3)
        linear_text_top = Text("Linear", font_size=24)
        linear_text_bot = Text("W_O", font_size=24)
        linear_text = VGroup(linear_text_top, linear_text_bot).arrange(DOWN, buff=0.2).move_to(linear_box.center())
        linear_layer = VGroup(linear_box, linear_text).move_to(ORIGIN)
        # Setup the Final Output Block
        # A single unified block, same total dimensions as the concatenated input
        output_rect = Rectangle(height=2.5, width=3.2, fill_color=TEAL, fill_opacity=0.8, stroke_color=WHITE, stroke_width=2)
        output_label = Text("Final Output", font_size=20).next_to(output_rect, UP)
        output_group = VGroup(output_rect, output_label)
        output_group.move_to(RIGHT * 4.5)
        # Arrows for flow
        arrow_in = Arrow(start=concat_rects.get_right(), end=linear_box.get_left(), color=GREY, buff=0.1)
        arrow_out = Arrow(start=linear_box.get_right(), end=output_rect.get_left(), color=GREY, buff=0.1)
        # ANIMATION SEQUENCE
        # Total duration target: ~12.26s
        # 1. Introduce the Concatenated Matrix (Start state)
        self.play(
            FadeIn(concat_group, shift=RIGHT),
            run_time=1.5
        )
        self.wait(0.5)
        # 2. Introduce the Linear Layer
        self.play(
            Create(linear_box),
            Write(linear_text),
            run_time=1.5
        )
        # 3. Flow: Concatenated Matrix moves into Linear Layer
        # We create a copy to animate the movement into the box
        moving_concat = concat_rects.copy()
        self.play(
            Create(arrow_in),
            moving_concat.animate.move_to(linear_box.center()).scale(0.8),
            run_time=2.0
        )
        # 4. Processing/Mixing Effect
        # The matrix disappears into the layer, layer pulses to indicate mixing
        self.play(
            FadeOut(moving_concat),
            linear_layer.animate.set_fill(color=GREY, opacity=0.2),
            run_time=0.5
        )
        self.play(
            linear_layer.animate.set_fill(color=BLACK, opacity=0),
            Indicate(linear_layer, color=TEAL, scale_factor=1.1),
            run_time=1.0
        )
        # 5. Output Emergence
        # The final output vector emerges from the linear layer
        # Position the output group at the center initially (hidden) then move it out
        output_group_start = output_group.copy().move_to(linear_box.center()).scale(0.8).set_opacity(0)
        self.play(
            ReplacementTransform(output_group_start, output_group),
            Create(arrow_out),
            run_time=2.5
        )
        # 6. Final Clean View
        # Fade out the input and intermediate arrows to focus on the result
        self.play(
            FadeOut(concat_group),
            FadeOut(arrow_in),
            FadeOut(linear_layer),
            FadeOut(arrow_out),
            output_group.animate.move_to(ORIGIN),
            run_time=2.0
        )
        self.wait(0.76)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 12.26
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
