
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
        # Scene 5: The Compressed Cache Strategy: Storing Only Latents (c_KV) and RoPE Keys - Part 3
        # 1. Setup Objects
        # Input Vector h_t (Tall rectangle representing high dimensionality)
        h_t_rect = Rectangle(height=3.0, width=0.5, color=BLUE, fill_opacity=0.6, stroke_color=BLUE_A)
        # Add internal lines to make it look like a vector
        h_t_lines = VGroup(*[
            Line(h_t_rect.get_left() + UP * y, h_t_rect.get_right() + UP * y, color=BLUE_E, stroke_width=1)
            for y in [-1.0, 0, 1.0]
        ])
        h_t_label = MarkupText("h<sub>t</sub>", font_size=36, color=BLUE).next_to(h_t_rect, UP, buff=0.2)
        input_group = VGroup(h_t_rect, h_t_lines, h_t_label).move_to(LEFT * 4.5)
        # Matrix W_DKV (Grid structure)
        matrix_rect = Rectangle(height=3.5, width=2.5, color=GREEN, fill_opacity=0.2, stroke_color=GREEN_A)
        # Grid lines for matrix
        grid_group = VGroup()
        for i in range(1, 4): # Vertical lines
            x_pos = (i / 4) * 2.5 - 1.25
            grid_group.add(Line(matrix_rect.get_top() + RIGHT * x_pos, matrix_rect.get_bottom() + RIGHT * x_pos, color=GREEN, stroke_opacity=0.3))
        for i in range(1, 6): # Horizontal lines
            y_pos = (i / 6) * 3.5 - 1.75
            grid_group.add(Line(matrix_rect.get_left() + UP * y_pos, matrix_rect.get_right() + UP * y_pos, color=GREEN, stroke_opacity=0.3))
        matrix_label = MarkupText("W<sub>DKV</sub>", font_size=36, color=GREEN).next_to(matrix_rect, UP, buff=0.2)
        matrix_group = VGroup(matrix_rect, grid_group, matrix_label).move_to(ORIGIN)
        # Output Vector c_KV (Compressed Latent Vector - Slim, intense glowing cylinder)
        # Represented as a rounded rectangle (capsule) to look like a cylinder
        c_kv_rect = RoundedRectangle(corner_radius=0.15, height=1.2, width=0.3, color=YELLOW, fill_opacity=1.0, stroke_color=WHITE, stroke_width=2)
        # Add a "glow" effect using a larger, transparent stroke behind it (simulated)
        c_kv_glow = RoundedRectangle(corner_radius=0.2, height=1.3, width=0.4, color=YELLOW, fill_opacity=0.0, stroke_opacity=0.5, stroke_width=8).move_to(c_kv_rect)
        c_kv_label = MarkupText("c<sub>KV</sub>", font_size=36, color=YELLOW).next_to(c_kv_rect, UP, buff=0.2)
        output_group = VGroup(c_kv_glow, c_kv_rect, c_kv_label).move_to(RIGHT * 4.5)
        # Equation
        equation = MarkupText(
            "c<sub>KV</sub> = W<sub>DKV</sub> h<sub>t</sub>", 
            font_size=48
        ).move_to(DOWN * 3)
        # 2. Animation Sequence (Target ~17.8s)
        # Phase 1: Introduce Input (0-3s)
        self.play(FadeIn(input_group, shift=RIGHT), run_time=2.0)
        self.wait(1.0)
        # Phase 2: Introduce Matrix (3-6s)
        self.play(Create(matrix_rect), FadeIn(grid_group), Write(matrix_label), run_time=2.0)
        self.wait(1.0)
        # Phase 3: The Projection Process (6-11s)
        # Create a proxy object to travel through the matrix
        traveller = h_t_rect.copy().set_fill(opacity=0).set_stroke(color=WHITE, width=2)
        self.add(traveller)
        # Move input into matrix
        self.play(traveller.animate.move_to(matrix_group.get_center()), run_time=1.5)
        # Transformation inside matrix (Flash/Compress)
        # Matrix glows to indicate computation
        self.play(
            matrix_rect.animate.set_fill(GREEN, opacity=0.6).set_stroke(width=4),
            traveller.animate.become(c_kv_rect.copy().move_to(matrix_group.get_center()).set_color(WHITE)),
            run_time=1.5
        )
        # Move result out to output position
        self.play(
            traveller.animate.move_to(c_kv_rect.get_center()),
            matrix_rect.animate.set_fill(GREEN, opacity=0.2).set_stroke(width=2), # Matrix return to normal
            run_time=1.5
        )
        # Reveal final output object
        self.remove(traveller)
        self.play(FadeIn(output_group), run_time=0.5)
        # Phase 4: Equation and Emphasis (11-17.8s)
        self.play(Write(equation), run_time=2.0)
        # Visual connection arrows
        arrow1 = Arrow(input_group.get_right(), matrix_group.get_left(), color=GREY, buff=0.1)
        arrow2 = Arrow(matrix_group.get_right(), output_group.get_left(), color=GREY, buff=0.1)
        self.play(GrowArrow(arrow1), GrowArrow(arrow2), run_time=1.5)
        # Highlight the size difference (Compression)
        self.play(
            Indicate(input_group[0], color=BLUE_B, scale_factor=1.05),
            Indicate(output_group[1], color=YELLOW_A, scale_factor=1.2), # Highlight the compressed nature
            run_time=1.5
        )
        # Final hold to match timing
        self.wait(1.828)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 17.828
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
