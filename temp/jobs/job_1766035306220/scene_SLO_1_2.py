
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
        # Scene 1: Visualizing the Standard Transformer Attention Block and KV Cache Constraints - Part 2
        # Create the initial K and V matrices (to be dissolved)
        k_rect = Rectangle(height=4, width=2, color=BLUE_C, fill_opacity=0.3)
        k_label = Text("Key Cache", font_size=24, color=BLUE_C).move_to(k_rect)
        k_group = VGroup(k_rect, k_label).shift(LEFT * 2.5)
        v_rect = Rectangle(height=4, width=2, color=RED_C, fill_opacity=0.3)
        v_label = Text("Value Cache", font_size=24, color=RED_C).move_to(v_rect)
        v_group = VGroup(v_rect, v_label).shift(RIGHT * 2.5)
        kv_cache_group = VGroup(k_group, v_group)
        # Add initial state
        self.add(kv_cache_group)
        self.wait(1)
        # Action 1: Dissolve K and V matrices
        self.play(FadeOut(kv_cache_group), run_time=1.5)
        # Action 2: Show input vector h_t
        # A tall, slim rectangle representing the input hidden state
        h_vec = Rectangle(height=3.5, width=0.6, color=BLUE, fill_opacity=0.6, stroke_color=BLUE_A)
        h_label = MarkupText("h<sub>t</sub>", font_size=32, color=BLUE).next_to(h_vec, UP)
        h_group = VGroup(h_vec, h_label).move_to(LEFT * 4)
        self.play(FadeIn(h_group, shift=RIGHT), run_time=1.5)
        # Action 3: Show Down-Projection Matrix W_DKV
        # A square-ish matrix representing the projection weights
        w_matrix = Rectangle(height=2.5, width=2.5, color=GREEN, fill_opacity=0.5, stroke_color=GREEN_A)
        # Add decorative grid lines to imply matrix structure
        grid_lines = VGroup()
        for i in range(1, 4):
            # Horizontal lines
            grid_lines.add(Line(
                start=w_matrix.get_left() + UP * (i * 0.6 - 1.2),
                end=w_matrix.get_right() + UP * (i * 0.6 - 1.2),
                color=GREEN_E, stroke_width=2
            ))
            # Vertical lines
            grid_lines.add(Line(
                start=w_matrix.get_top() + RIGHT * (i * 0.6 - 1.2),
                end=w_matrix.get_bottom() + RIGHT * (i * 0.6 - 1.2),
                color=GREEN_E, stroke_width=2
            ))
        w_label = MarkupText("W<sub>DKV</sub>", font_size=32, color=GREEN).next_to(w_matrix, UP)
        w_group = VGroup(w_matrix, grid_lines, w_label).move_to(ORIGIN)
        self.play(FadeIn(w_group, shift=UP), run_time=1.5)
        # Action 4: Pass h_t through W_DKV to create c_KV
        # Create a "signal" copy of h_t that moves into the matrix
        signal_in = h_vec.copy().set_color(YELLOW).set_fill(opacity=0.8)
        self.play(signal_in.animate.move_to(w_matrix.get_center()).scale(0.5), run_time=1.0)
        self.play(FadeOut(signal_in), w_matrix.animate.set_fill(color=GREEN_A, opacity=0.9), run_time=0.5)
        # Create the compressed latent vector c_KV
        # It is shorter and narrower (compressed) and purple
        c_vec = Rectangle(height=1.8, width=0.4, color=PURPLE, fill_opacity=0.9, stroke_color=WHITE)
        # Add a glow effect using a blurred, larger rectangle behind it
        c_glow = Rectangle(height=2.0, width=0.6, color=PURPLE, fill_opacity=0.4, stroke_width=0)
        c_label = MarkupText("c<sub>KV</sub>", font_size=32, color=PURPLE).next_to(c_vec, UP)
        c_group = VGroup(c_glow, c_vec, c_label).move_to(w_matrix.get_center())
        # Matrix flashes back to normal as c_KV emerges
        self.play(
            w_matrix.animate.set_fill(color=GREEN, opacity=0.5),
            c_group.animate.move_to(RIGHT * 4),
            FadeIn(c_group),
            run_time=1.5
        )
        # Action 5: Display mathematical notation
        equation = MarkupText(
            "c<sub>KV</sub><sup>t</sup> = W<sub>DKV</sub> h<sub>t</sub>",
            font_size=40
        ).to_edge(DOWN, buff=1.5)
        self.play(Write(equation), run_time=2.0)
        # Final hold to match narration timing
        self.wait(3.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 14.684
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
