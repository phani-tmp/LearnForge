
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
        # Scene 3: Attention Calculation and Up-Projections (W_UQ, W_UK) within the MLA Mechanism - Part 3
        # 1. SETUP OBJECTS
        # Input Representation (Hidden State)
        input_rect = Rectangle(height=4, width=0.8, fill_color=GREY_D, fill_opacity=0.8, color=WHITE)
        input_rect.move_to(LEFT * 5)
        input_label = Text("Hidden State", font_size=20).next_to(input_rect, UP)
        input_group = VGroup(input_rect, input_label)
        # The Split Point
        split_point = LEFT * 2
        # Branch 1: Content Compression (Downwards)
        c_kv_pos = RIGHT * 1.5 + DOWN * 1.5
        # A thick arrow representing heavy content flow
        content_arrow = Arrow(start=split_point, end=c_kv_pos, color=TEAL, stroke_width=8, buff=0.1)
        # The compressed sphere
        c_kv_sphere = Circle(radius=0.7, color=TEAL, fill_opacity=0.6).move_to(c_kv_pos)
        c_kv_text = Text("c_KV", font_size=24, color=WHITE).move_to(c_kv_pos)
        c_kv_group = VGroup(c_kv_sphere, c_kv_text)
        # Branch 2: RoPE (Upwards/Bypassing)
        k_r_pos = RIGHT * 1.5 + UP * 1.5
        # A thinner, curved path to show "bypassing" or "side-channel"
        rope_path = CubicBezier(
            split_point, 
            split_point + UP * 2, 
            k_r_pos + LEFT * 2, 
            k_r_pos, 
            color=BLUE
        )
        rope_label = Text("RoPE", font_size=20, color=BLUE).next_to(rope_path, UP, buff=0.1)
        # The RoPE Vector (k_R)
        k_r_vec = Arrow(start=k_r_pos, end=k_r_pos + RIGHT * 2, color=BLUE, buff=0, max_tip_length_to_length_ratio=0.2)
        k_r_text = Text("k_R", font_size=24, color=BLUE).next_to(k_r_vec, UP)
        k_r_group = VGroup(k_r_vec, k_r_text)
        # Connection from input to split
        input_feed = Line(start=input_rect.get_right(), end=split_point, color=GREY)
        # 2. ANIMATION SEQUENCE
        # Phase 1: Introduce Input and Content Flow (0s - 4s)
        self.play(FadeIn(input_group), Create(input_feed), run_time=1.5)
        self.wait(0.5)
        # Show the main compression branch forming
        self.play(
            GrowArrow(content_arrow),
            run_time=1.5
        )
        self.play(
            ReplacementTransform(content_arrow.copy(), c_kv_group),
            run_time=1.0
        )
        # Phase 2: The Problem & Solution (4s - 9s)
        # Narration: "However, compressing positional data can confuse the model..."
        # Visual: Flash the c_KV sphere red briefly to imply loss of position info
        self.play(
            c_kv_sphere.animate.set_color(RED),
            run_time=0.5
        )
        self.play(
            c_kv_sphere.animate.set_color(TEAL),
            run_time=0.5
        )
        # Narration: "...We solve this with De-coupled Rotary Positional Embeddings."
        # Visual: Create the RoPE path glowing
        rope_glow = rope_path.copy().set_stroke(width=8, opacity=0.3, color=BLUE_A)
        self.play(
            Create(rope_path),
            FadeIn(rope_glow),
            Write(rope_label),
            run_time=2.5
        )
        # Phase 3: Forming the Vector (9s - 12s)
        # Narration: "The positional information bypasses the compression entirely..."
        # Animate a pulse traveling along the RoPE path
        pulse_dot = Dot(color=BLUE_E, radius=0.1)
        self.play(MoveAlongPath(pulse_dot, rope_path), run_time=1.5)
        self.remove(pulse_dot)
        # Form the k_R vector
        self.play(
            GrowArrow(k_r_vec),
            Write(k_r_text),
            run_time=1.5
        )
        # Phase 4: Final Emphasis (12s - 14.6s)
        # Highlight the separation between the compressed sphere and the RoPE vector
        self.play(
            Indicate(c_kv_group, color=TEAL_A, scale_factor=1.1),
            Indicate(k_r_group, color=BLUE_A, scale_factor=1.1),
            run_time=2.6
        )
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 14.636
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
