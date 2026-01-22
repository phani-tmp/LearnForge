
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
        # Scene 2: The De-coupled Rotary Positional Embeddings (RoPE) and Efficient Inference Caching - Part 3
        # 1. Setup Input Data
        # Representing the hidden state or query/key input
        input_rect = Rectangle(width=2.5, height=1.2, color=BLUE, fill_opacity=0.2)
        input_text = Text("Input", font_size=36, color=BLUE_A).move_to(input_rect)
        input_group = VGroup(input_rect, input_text).move_to(LEFT * 4)
        # 2. Setup Branches (Paths)
        # Top Path: Content (Compressed)
        # Bottom Path: Position (RoPE)
        split_point = input_rect.get_right()
        top_target = RIGHT * 2 + UP * 1.5
        bottom_target = RIGHT * 2 + DOWN * 1.5
        path_top = Line(split_point, top_target, color=GREEN)
        path_bottom = Line(split_point, bottom_target, color=YELLOW)
        # 3. Content Branch Objects (c_KV)
        # Box for compressed content
        content_box = Rectangle(width=2.0, height=1.2, color=GREEN, fill_opacity=0.2).move_to(top_target)
        # Text: c_KV (Manual subscript)
        c_char = Text("c", font_size=48, color=GREEN_A)
        kv_char = Text("KV", font_size=28, color=GREEN_A)
        kv_char.next_to(c_char, RIGHT, buff=0.05, aligned_edge=DOWN)
        c_kv_label = VGroup(c_char, kv_char).move_to(content_box)
        content_group = VGroup(content_box, c_kv_label)
        # 4. Position Branch Objects (k^R)
        # Circle for Rotary Embedding visualization
        rope_circle = Circle(radius=1.0, color=YELLOW, fill_opacity=0.1).move_to(bottom_target)
        rope_center = rope_circle.get_center()
        # The vector to rotate
        rope_vector = Arrow(rope_center, rope_center + UP * 0.8, color=YELLOW, buff=0, stroke_width=4)
        # Text: k^R (Manual superscript)
        k_char = Text("k", font_size=48, color=YELLOW_A)
        r_char = Text("R", font_size=28, color=YELLOW_A)
        r_char.next_to(k_char, RIGHT, buff=0.05, aligned_edge=UP)
        k_r_label = VGroup(k_char, r_char).next_to(rope_circle, RIGHT, buff=0.5)
        # A spiral path to visualize the "history" of rotation or the concept
        spiral_path = TracedPath(rope_vector.get_end, stroke_color=YELLOW_E, stroke_width=2, dissipating_time=1.5)
        # Helper for flow animation
        def get_flow_dot(path, color):
            dot = Dot(color=color, radius=0.08)
            return MoveAlongPath(dot, path, run_time=1.5, rate_func=linear)
        # ANIMATION SEQUENCE (Total ~13.8s)
        # 0.0s - 2.0s: Introduction of Input and Split
        self.play(FadeIn(input_group, shift=RIGHT), run_time=1.0)
        self.play(
            Create(path_top),
            Create(path_bottom),
            run_time=1.0
        )
        # 2.0s - 5.0s: Form the branches
        self.play(
            FadeIn(content_group, shift=LEFT),
            FadeIn(rope_circle, shift=LEFT),
            GrowArrow(rope_vector),
            Write(k_r_label),
            run_time=2.0
        )
        # Visualize Data Flowing
        self.play(
            get_flow_dot(path_top, GREEN_B),
            get_flow_dot(path_bottom, YELLOW_B),
            run_time=1.0
        )
        # 5.0s - 11.0s: RoPE Animation
        # "Positional information is handled in a separate, lightweight branch"
        # Emphasize the bottom branch
        self.play(
            content_group.animate.set_opacity(0.3),
            rope_circle.animate.set_stroke(opacity=1.0),
            rope_vector.animate.scale(1.1),
            run_time=1.0
        )
        # Add the spiral trace
        self.add(spiral_path)
        # Rotate the vector to simulate position encoding
        # Showing rotation as a function of position
        rotation_angles = [PI/4, PI/2, 3*PI/4, PI, 5*PI/4]
        for angle in rotation_angles:
            self.play(
                Rotate(rope_vector, angle=PI/4, about_point=rope_center),
                run_time=0.8,
                rate_func=smooth
            )
        # 11.0s - 13.8s: Conclusion / Re-integration visual
        # Bring content back to focus
        self.play(
            content_group.animate.set_opacity(1.0),
            rope_vector.animate.scale(1/1.1),
            FadeOut(spiral_path),
            run_time=1.5
        )
        # Final hold to match duration
        self.wait(1.3)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 13.868
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
