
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
        # Scene 3: Implementing De-coupled Rotary Positional Embeddings (RoPE) - Part 6
        # 1. Setup Objects
        # ----------------
        # Input Query Vector
        input_box = Rectangle(width=1.5, height=3.5, color=BLUE, fill_opacity=0.2)
        input_label = Text("Input Query", font_size=24, color=BLUE).next_to(input_box, UP)
        input_group = VGroup(input_box, input_label).to_edge(LEFT, buff=1.0)
        # Branching Arrows
        arrow_top = Arrow(start=input_box.get_right(), end=input_box.get_right() + RIGHT*2 + UP*1.5, color=GREY)
        arrow_bottom = Arrow(start=input_box.get_right(), end=input_box.get_right() + RIGHT*2 + DOWN*1.5, color=GREY)
        # --- Top Branch: Latent Query (c_Q) ---
        # Representation: A dense vertical vector
        latent_vec = Rectangle(width=0.8, height=2.5, color=TEAL, fill_opacity=0.4)
        # Manual Text construction for c_Q (No LaTeX)
        l_txt_main = Text("c", font_size=36, color=TEAL)
        l_txt_sub = Text("Q", font_size=20, color=TEAL).next_to(l_txt_main, DR, buff=0.02).shift(UP*0.1)
        latent_label = VGroup(l_txt_main, l_txt_sub).next_to(latent_vec, UP)
        latent_desc = Text("Latent Vector", font_size=20, color=GREY).next_to(latent_vec, RIGHT)
        latent_group = VGroup(latent_vec, latent_label, latent_desc)
        latent_group.move_to(arrow_top.get_end() + RIGHT*1.0)
        # --- Bottom Branch: Rotary Query (q^R) ---
        # Representation: A unit circle with a vector
        rotary_plane = Circle(radius=1.2, color=WHITE, stroke_opacity=0.5)
        center_point = rotary_plane.get_center()
        # The Query Rotary Vector
        q_vec_arrow = Arrow(start=ORIGIN, end=RIGHT*1.2, color=BLUE, buff=0)
        # Manual Text construction for q^R
        q_txt_main = Text("q", font_size=36, color=BLUE)
        q_txt_sup = Text("R", font_size=20, color=BLUE).next_to(q_txt_main, UR, buff=0.02).shift(DOWN*0.1)
        q_label = VGroup(q_txt_main, q_txt_sup).next_to(q_vec_arrow.get_end(), RIGHT)
        rotary_content = VGroup(q_vec_arrow, q_label)
        rotary_content.move_to(center_point) # Center the arrow start
        # Shift arrow so start is at center
        q_vec_arrow.put_start_and_end_on(rotary_plane.get_center(), rotary_plane.get_center() + UR*1.2)
        q_label.next_to(q_vec_arrow.get_end(), UR, buff=0.1)
        # Ghost Key Vector (k^R) for comparison
        # Showing it exists in the same space
        k_vec_arrow = Arrow(start=rotary_plane.get_center(), end=rotary_plane.get_center() + DR*1.2, color=GREEN, buff=0)
        k_txt_main = Text("k", font_size=36, color=GREEN)
        k_txt_sup = Text("R", font_size=20, color=GREEN).next_to(k_txt_main, UR, buff=0.02).shift(DOWN*0.1)
        k_label = VGroup(k_txt_main, k_txt_sup).next_to(k_vec_arrow.get_end(), DR, buff=0.1)
        k_group = VGroup(k_vec_arrow, k_label).set_opacity(0.5) # Faded to show it's a reference
        rotary_group = VGroup(rotary_plane, rotary_content, k_group)
        rotary_group.move_to(arrow_bottom.get_end() + RIGHT*1.5)
        # 2. Animations
        # -------------
        # A. Introduce Input (0s - 2s)
        self.play(FadeIn(input_group), run_time=1.5)
        self.wait(0.5)
        # B. The Split (2s - 6s)
        # "The Query side mirrors this split structure perfectly..."
        self.play(
            GrowArrow(arrow_top),
            GrowArrow(arrow_bottom),
            run_time=1.5
        )
        # "...compressed into a latent vector..."
        self.play(
            FadeIn(latent_group, shift=LEFT),
            run_time=1.5
        )
        self.wait(0.5)
        # C. The Rotary Part (6s - 10s)
        # "...and decoupled into a separate rotary part..."
        self.play(
            Create(rotary_plane),
            GrowArrow(q_vec_arrow),
            Write(q_label),
            run_time=2.0
        )
        # Introduce the ghost key to show relationship
        self.play(
            FadeIn(k_group),
            run_time=1.0
        )
        # D. Geometric Preservation / Rotation (10s - 14.66s)
        # "...ensuring the geometric relationship between Query and Key is preserved."
        # Rotate both vectors around the center of the circle
        rotary_center = rotary_plane.get_center()
        # Create a rotation animation
        # We rotate both q (Blue) and k (Green) by the same angle to show relative position is preserved
        angle_delta = 2.0  # Radians
        self.play(
            Rotate(q_vec_arrow, angle=angle_delta, about_point=rotary_center),
            Rotate(q_label, angle=angle_delta, about_point=rotary_center), # Rotate position of label
            Rotate(k_vec_arrow, angle=angle_delta, about_point=rotary_center),
            Rotate(k_label, angle=angle_delta, about_point=rotary_center), # Rotate position of label
            run_time=4.0,
            rate_func=linear
        )
        # Correct label orientation after rotation (optional polish, usually fast enough to not notice, 
        # but let's just keep them upright for readability if we were doing a transform, 
        # but Rotate moves them physically. Let's just end scene.)
        self.wait(0.66)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 14.66
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
