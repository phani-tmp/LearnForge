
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
        # Header setup
        header = Text("SLO 3: High-Level Architecture", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Setup the stacks
        n_layers = 5
        layer_width = 2.5
        layer_height = 0.6
        spacing = 0.15
        # Encoder Stack (Left, Blue)
        encoder_group = VGroup()
        for i in range(n_layers):
            rect = Rectangle(width=layer_width, height=layer_height, color=BLUE, fill_opacity=0.3)
            encoder_group.add(rect)
        encoder_group.arrange(UP, buff=spacing)
        encoder_group.shift(LEFT * 3.5)
        encoder_label = Text("Encoder", font_size=36, color=BLUE).next_to(encoder_group, UP)
        # Decoder Stack (Right, Orange)
        decoder_group = VGroup()
        for i in range(n_layers):
            rect = Rectangle(width=layer_width, height=layer_height, color=ORANGE, fill_opacity=0.3)
            decoder_group.add(rect)
        decoder_group.arrange(UP, buff=spacing)
        decoder_group.shift(RIGHT * 3.5)
        decoder_label = Text("Decoder", font_size=36, color=ORANGE).next_to(decoder_group, UP)
        # 1. Visualize Architecture
        self.play(
            LaggedStart(
                *[Create(layer) for layer in encoder_group],
                lag_ratio=0.1
            ),
            LaggedStart(
                *[Create(layer) for layer in decoder_group],
                lag_ratio=0.1
            ),
            Write(encoder_label),
            Write(decoder_label),
            run_time=2.0
        )
        # 2. Input Processing (Encoder)
        # Create input vectors (squares)
        input_vectors = VGroup(*[Square(side_length=0.4, color=WHITE, fill_opacity=0.8) for _ in range(3)])
        input_vectors.arrange(RIGHT, buff=0.2)
        input_vectors.next_to(encoder_group, DOWN, buff=1.0)
        self.play(FadeIn(input_vectors, shift=UP), run_time=1.0)
        # Move inputs up through the encoder
        self.play(
            input_vectors.animate.move_to(encoder_group.get_top() + UP * 0.5),
            # Flash layers as they pass to imply processing
            LaggedStart(*[Indicate(layer, color=TEAL) for layer in encoder_group], lag_ratio=0.2, run_time=1.5),
            run_time=2.0
        )
        # 3. Context Matrix Formation
        # Inputs transform into a glowing matrix block between the stacks
        context_matrix = Rectangle(width=1.0, height=3.5, color=YELLOW, fill_opacity=0.6)
        context_matrix.move_to(ORIGIN) # Center of screen
        context_label = Text("Context", font_size=24, color=BLACK).move_to(context_matrix)
        context_group = VGroup(context_matrix, context_label)
        self.play(
            ReplacementTransform(input_vectors, context_group),
            encoder_group.animate.set_opacity(0.15), # Dim encoder to focus
            run_time=1.5
        )
        # 4. Cross-Attention Connections
        # Lines from Context Matrix to every Decoder layer
        connections = VGroup()
        for layer in decoder_group:
            # Draw line from right side of context to left side of decoder layer
            line = Line(
                start=context_matrix.get_right(),
                end=layer.get_left(),
                color=YELLOW,
                stroke_width=2
            )
            connections.add(line)
        self.play(
            Create(connections, lag_ratio=0.1),
            context_matrix.animate.set_stroke(width=6, opacity=1).set_fill(opacity=0.8),
            run_time=1.5
        )
        # 5. Autoregressive Loop (The "Show, Don't Tell" finale)
        # Generate 2 tokens sequentially
        for i in range(2):
            # Start token at bottom of decoder
            token = Circle(radius=0.2, color=WHITE, fill_opacity=1)
            token.move_to(decoder_group.get_bottom() + DOWN * 0.5)
            if i == 0:
                self.play(FadeIn(token, scale=0.5), run_time=0.5)
            # Move up through decoder (processing)
            self.play(
                token.animate.move_to(decoder_group.get_top() + UP * 0.5),
                # Flash decoder layers and connections to show they use the context
                LaggedStart(*[Indicate(l, color=YELLOW) for l in decoder_group], lag_ratio=0.1, run_time=1.0),
                ShowPassingFlash(connections.copy().set_color(WHITE), time_width=0.5, run_time=1.0),
                run_time=1.5
            )
            # The Loop Back
            # Create a parabolic arc from top back to bottom
            start_point = token.get_center()
            end_point = decoder_group.get_bottom() + DOWN * 0.5
            # Control point for curve (right side)
            control_point = (start_point + end_point) / 2 + RIGHT * 2.5
            # Draw the path curve invisibly first
            path = CubicBezier(start_point, start_point + RIGHT, end_point + RIGHT, end_point)
            # Animate the token looping back
            self.play(
                MoveAlongPath(token, path),
                run_time=1.5,
                rate_func=smooth
            )
            # Leave a "ghost" of the token at the bottom for the next step context
            ghost = token.copy().set_opacity(0.5)
            self.add(ghost)
            # Slight pause between generations
            self.wait(0.192)
        # Final hold to fill time
        self.wait(0.5)
        
        # Dynamic Duration Hold
        # We wait for the specific audio duration passed by the engine
        self.wait(16.192)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
