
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
        # 1. SETUP OBJECTS
        # Input Vector h_t (High Dimensional)
        # Visual: Tall rectangle to represent high dimensionality
        h_height = 4.5
        h_width = 0.7
        h_rect = Rectangle(height=h_height, width=h_width, color=BLUE, fill_color=BLUE, fill_opacity=0.3)
        # Add horizontal lines to suggest vector elements
        h_lines = VGroup()
        for i in range(1, 9):
            y_pos = h_rect.get_top()[1] - (h_height / 9) * i
            line = Line(
                start=[h_rect.get_left()[0], y_pos, 0],
                end=[h_rect.get_right()[0], y_pos, 0],
                color=BLUE,
                stroke_width=2
            )
            h_lines.add(line)
        h_label = Text("h_t", font_size=32).next_to(h_rect, UP)
        h_desc = Text("Input", font_size=20, color=WHITE).next_to(h_rect, DOWN)
        h_group = VGroup(h_rect, h_lines, h_label, h_desc).move_to(LEFT * 4.5)
        # Matrix W_DKV (Down-Projection)
        # Visual: A square block acting as the processor
        w_size = 2.5
        w_rect = Square(side_length=w_size, color=YELLOW, fill_color=YELLOW, fill_opacity=0.2)
        w_label = Text("W_DKV", font_size=32).move_to(w_rect.get_center())
        w_desc = Text("Down-Projection", font_size=20, color=WHITE).next_to(w_rect, DOWN)
        w_group = VGroup(w_rect, w_label, w_desc).move_to(ORIGIN)
        # Output Vector c_KV (Compressed Latent)
        # Visual: Significantly shorter rectangle
        c_height = 1.2 # Much smaller than 4.5
        c_width = 0.7
        c_rect = Rectangle(height=c_height, width=c_width, color=GREEN, fill_color=GREEN, fill_opacity=0.8)
        c_label = Text("c_KV", font_size=32).next_to(c_rect, UP)
        c_desc = Text("Compressed", font_size=20, color=WHITE).next_to(c_rect, DOWN)
        c_group = VGroup(c_rect, c_label, c_desc).move_to(RIGHT * 4.5)
        # Equation (Using Text to avoid LaTeX)
        eq_text = Text("c_KV = W_DKV * h_t", font_size=36)
        eq_text.to_edge(DOWN, buff=0.8)
        # 2. ANIMATION SEQUENCE
        # Phase 1: Introduce Input (0-3s)
        self.play(FadeIn(h_group), run_time=2)
        self.wait(1)
        # Phase 2: Introduce Transformation Matrix (3-5s)
        self.play(FadeIn(w_group), run_time=2)
        # Phase 3: The Compression Flow (5-12s)
        # Create a copy of the input vector to act as the "signal"
        signal = h_rect.copy().set_fill(opacity=0.6).set_stroke(width=0)
        # Move signal into the matrix
        self.play(signal.animate.move_to(w_rect.get_center()), run_time=1.5)
        # Transform signal: Shrink and change color inside the matrix
        # This visualizes the "squeezing" of information
        compressed_signal = Rectangle(
            height=c_height,
            width=c_width,
            color=GREEN,
            fill_color=GREEN,
            fill_opacity=0.6
        ).move_to(w_rect.get_center())
        self.play(
            ReplacementTransform(signal, compressed_signal),
            Indicate(w_rect, color=WHITE, scale_factor=1.1), # Effect for processing
            run_time=1.5
        )
        self.wait(0.5)
        # Move compressed signal out to final position
        self.play(
            compressed_signal.animate.move_to(c_rect.get_center()),
            run_time=1.5
        )
        # Finalize the output object
        self.play(
            ReplacementTransform(compressed_signal, c_rect),
            Write(c_label),
            FadeIn(c_desc),
            run_time=1
        )
        # Add arrows to show the permanent path
        arrow1 = Arrow(start=h_rect.get_right(), end=w_rect.get_left(), buff=0.2, color=WHITE)
        arrow2 = Arrow(start=w_rect.get_right(), end=c_rect.get_left(), buff=0.2, color=WHITE)
        self.play(Create(arrow1), Create(arrow2), run_time=1)
        # Phase 4: Equation and Size Comparison (12-20s)
        self.play(Write(eq_text), run_time=2)
        self.wait(1)
        # Highlight size difference using Lines instead of Brace (Brace uses LaTeX often)
        line_h = Line(
            start=h_rect.get_top() + LEFT * 0.5,
            end=h_rect.get_bottom() + LEFT * 0.5,
            color=BLUE
        )
        text_h = Text("High Dim", font_size=20).next_to(line_h, LEFT)
        line_c = Line(
            start=c_rect.get_top() + RIGHT * 0.5,
            end=c_rect.get_bottom() + RIGHT * 0.5,
            color=GREEN
        )
        text_c = Text("Low Dim", font_size=20).next_to(line_c, RIGHT)
        self.play(
            Create(line_h), Write(text_h),
            Create(line_c), Write(text_c),
            run_time=2
        )
        # Final emphasis on the compressed vector
        self.play(Indicate(c_rect, scale_factor=1.2, color=WHITE), run_time=1.5)
        self.wait(1.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 20.156
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
