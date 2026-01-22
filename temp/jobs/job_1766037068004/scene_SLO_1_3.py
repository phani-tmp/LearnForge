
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
        # Objects definition
        # Input Latent State
        input_rect = Rectangle(height=2.0, width=1.2, color=WHITE).set_fill(GREY, opacity=0.3)
        input_rect.to_edge(LEFT, buff=1.0)
        input_text = Text("Input", font_size=24).move_to(input_rect)
        input_group = VGroup(input_rect, input_text)
        # Compression Path (Bottom Branch) - Establishing context
        # Represents the Low-Rank Compression from previous parts
        comp_arrow = Arrow(start=input_rect.get_right(), end=input_rect.get_right() + RIGHT * 2 + DOWN * 1.5, color=BLUE, buff=0.1)
        comp_box = Rectangle(height=1.0, width=2.2, color=BLUE).set_fill(BLUE, opacity=0.2)
        comp_box.next_to(comp_arrow.get_end(), RIGHT, buff=0.1)
        comp_label = Text("Compress", font_size=20).move_to(comp_box)
        # c_KV Node
        c_char = Text("c", font_size=36, color=BLUE, slant=ITALIC)
        kv_sub = Text("KV", font_size=20, color=BLUE).next_to(c_char, DR, buff=0.05).shift(UP * 0.05)
        c_kv_label = VGroup(c_char, kv_sub)
        c_kv_circle = Circle(radius=0.5, color=BLUE).set_fill(BLUE, opacity=0.5)
        c_kv_circle.next_to(comp_box, RIGHT, buff=1.0)
        c_kv_label.move_to(c_kv_circle)
        c_kv_group = VGroup(c_kv_circle, c_kv_label)
        comp_out_arrow = Arrow(start=comp_box.get_right(), end=c_kv_circle.get_left(), color=BLUE, buff=0.1)
        compression_group = VGroup(comp_arrow, comp_box, comp_label, comp_out_arrow, c_kv_group)
        # RoPE Path (Top Branch) - The new "Decoupled" path
        rope_arrow = Arrow(start=input_rect.get_right(), end=input_rect.get_right() + RIGHT * 2 + UP * 1.5, color=YELLOW, buff=0.1)
        rope_box = Rectangle(height=1.0, width=2.2, color=YELLOW).set_fill(YELLOW, opacity=0.2)
        rope_box.next_to(rope_arrow.get_end(), RIGHT, buff=0.1)
        rope_label = Text("RoPE", font_size=24).move_to(rope_box)
        rope_group = VGroup(rope_box, rope_label)
        # k_R Vector Node
        k_char = Text("k", font_size=36, color=YELLOW, slant=ITALIC)
        r_sub = Text("R", font_size=24, color=YELLOW).next_to(k_char, DR, buff=0.05).shift(UP * 0.05)
        k_r_label = VGroup(k_char, r_sub)
        k_r_circle = Circle(radius=0.5, color=YELLOW).set_fill(YELLOW, opacity=0.5)
        k_r_circle.next_to(rope_box, RIGHT, buff=1.0)
        # Align vertically with c_kv for comparison
        k_r_circle.match_x(c_kv_circle)
        k_r_label.move_to(k_r_circle)
        k_r_group = VGroup(k_r_circle, k_r_label)
        rope_out_arrow = Arrow(start=rope_box.get_right(), end=k_r_circle.get_left(), color=YELLOW, buff=0.1)
        # Explanatory Text
        desc_text = Text("Decoupled Position", font_size=32, color=WHITE).to_edge(UP)
        # Animation Sequence
        # 1. Setup Scene: Input and Compression (Context)
        self.play(FadeIn(input_group), run_time=1.0)
        self.play(
            GrowArrow(comp_arrow),
            FadeIn(comp_box),
            Write(comp_label),
            run_time=1.5
        )
        self.play(
            GrowArrow(comp_out_arrow),
            FadeIn(c_kv_group),
            run_time=1.5
        )
        self.wait(0.5)
        # 2. The Split: Show parallel branch for RoPE
        self.play(GrowArrow(rope_arrow), run_time=2.0)
        # 3. The RoPE Block
        self.play(
            FadeIn(rope_box),
            Write(rope_label),
            run_time=1.5
        )
        self.wait(0.5)
        # 4. Generation of k_R
        self.play(
            GrowArrow(rope_out_arrow),
            FadeIn(k_r_group),
            run_time=2.0
        )
        # 5. Comparison / Independence
        # Highlight both nodes to show they exist separately
        self.play(
            c_kv_circle.animate.set_stroke(width=8, opacity=1),
            k_r_circle.animate.set_stroke(width=8, opacity=1),
            Write(desc_text),
            run_time=2.0
        )
        self.play(
            c_kv_circle.animate.set_stroke(width=4, opacity=1),
            k_r_circle.animate.set_stroke(width=4, opacity=1),
            run_time=1.5
        )
        # 6. Final Hold
        self.wait(4.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 18.956
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
