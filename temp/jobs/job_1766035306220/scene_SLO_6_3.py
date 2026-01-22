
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
        # Scene 6: Optimization: Absorbed Matrix Multiplications - Part 3
        # Visualizing the splitting of the input signal into Content (c_KV) and Position (RoPE/k_R)
        # 1. Setup Input Vector (Left)
        input_rect = Rectangle(height=3.0, width=0.8, color=BLUE, fill_opacity=0.5)
        input_label = Text("Input", font_size=24).next_to(input_rect, UP)
        input_group = VGroup(input_rect, input_label).to_edge(LEFT, buff=1.5)
        # 2. Setup Destination Vectors (Right)
        # The Compressed Latent (Content) - Centered
        c_kv_rect = Rectangle(height=2.0, width=0.8, color=GREEN, fill_opacity=0.5)
        c_kv_text = Text("c_KV", font_size=24).move_to(c_kv_rect.get_center())
        c_kv_sub = Text("Content", font_size=16, color=GREEN_A).next_to(c_kv_rect, DOWN)
        c_kv_group = VGroup(c_kv_rect, c_kv_text, c_kv_sub).shift(RIGHT * 2 + DOWN * 0.5)
        # The RoPE Key (Position) - Upper Branch
        k_r_rect = Rectangle(height=1.0, width=0.8, color=YELLOW, fill_opacity=0.5)
        k_r_text = Text("k_R", font_size=24).move_to(k_r_rect.get_center())
        k_r_sub = Text("Position", font_size=16, color=YELLOW_A).next_to(k_r_rect, UP)
        k_r_group = VGroup(k_r_rect, k_r_text, k_r_sub).align_to(c_kv_group, RIGHT).shift(UP * 2.5)
        # 3. Connection Paths
        # Split point just right of input
        split_point = input_rect.get_right() + RIGHT * 1.0
        # Path 1: Content (Thick)
        path_content_line1 = Line(input_rect.get_right(), split_point, color=BLUE)
        path_content_line2 = Line(split_point, c_kv_rect.get_left(), color=GREEN)
        path_content = VGroup(path_content_line1, path_content_line2)
        # Path 2: Position (Thin)
        # Curves up from split point to k_r
        path_pos_line = CubicBezier(
            split_point,
            split_point + RIGHT * 1.0,
            k_r_rect.get_left() + LEFT * 1.0,
            k_r_rect.get_left(),
            color=YELLOW
        )
        # 4. RoPE Visualization Elements
        # A visual representation of rotation (theta) wrapping the top path
        rope_circle = Circle(radius=0.3, color=YELLOW_D).move_to(path_pos_line.point_from_proportion(0.5))
        rope_arrow = Arrow(
            start=rope_circle.get_top(), 
            end=rope_circle.get_right(), 
            path_arc=-1.5, 
            color=YELLOW, 
            buff=0,
            stroke_width=2,
            max_tip_length_to_length_ratio=0.2
        ).move_to(rope_circle)
        rope_label = Text("RoPE", font_size=18, color=YELLOW).next_to(rope_circle, UP)
        theta_symbol = Text("θ", font_size=24, color=YELLOW).move_to(rope_circle)
        rope_visuals = VGroup(rope_circle, rope_arrow, rope_label, theta_symbol)
        # ANIMATION SEQUENCE (Total ~19s)
        # Step 1: Introduce Input (2s)
        self.play(FadeIn(input_group, shift=RIGHT), run_time=1.5)
        self.wait(0.5)
        # Step 2: Begin the Split (Flow lines) (4s)
        # Show the signal leaving the input
        self.play(Create(path_content_line1), run_time=1.0)
        # Branch out
        self.play(
            Create(path_content_line2),
            Create(path_pos_line),
            run_time=2.0
        )
        self.wait(1.0)
        # Step 3: Form the Destinations (4s)
        # "Content goes into the compressed latent"
        self.play(
            FadeIn(c_kv_group, shift=LEFT),
            path_content_line2.animate.set_stroke(width=6), # Thicken content path
            run_time=1.5
        )
        # "While positional information travels a separate path"
        self.play(
            FadeIn(k_r_group, shift=LEFT),
            run_time=1.5
        )
        self.wait(1.0)
        # Step 4: Apply RoPE (4s)
        # "Uses De-coupled Rotary Positional Embeddings"
        self.play(
            FadeIn(rope_visuals, scale=0.5),
            run_time=1.0
        )
        # Animate the rotation symbol spinning to emphasize operation
        self.play(
            Rotate(rope_arrow, angle=-2*PI, about_point=rope_circle.get_center()),
            Flash(k_r_rect, color=YELLOW, line_length=0.2),
            run_time=2.0
        )
        self.wait(1.0)
        # Step 5: Emphasize Decoupling (4s)
        # Highlight that they are separate
        highlight_content = SurroundingRectangle(c_kv_group, color=GREEN, buff=0.1)
        highlight_pos = SurroundingRectangle(k_r_group, color=YELLOW, buff=0.1)
        self.play(
            Create(highlight_content),
            Create(highlight_pos),
            run_time=1.5
        )
        # Pulse the paths to show data flowing independently
        self.play(
            Indicate(path_content, color=GREEN_B),
            Indicate(path_pos_line, color=YELLOW_B),
            run_time=1.5
        )
        # Cleanup (1s)
        self.play(
            FadeOut(highlight_content),
            FadeOut(highlight_pos),
            run_time=1.0
        )
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 19.244
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
