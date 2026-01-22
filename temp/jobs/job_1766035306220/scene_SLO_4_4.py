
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
        # ---------------------------------------------------------
        # Helper Function for Text with Subscripts (No LaTeX)
        # ---------------------------------------------------------
        def get_subscript_text(main_char, sub_char, color=WHITE, font_size=48):
            """Creates a text object with a simulated subscript."""
            main = Text(main_char, font_size=font_size, color=color)
            sub = Text(sub_char, font_size=int(font_size * 0.6), color=color)
            # Position subscript: Down and Right relative to main
            sub.next_to(main, DR, buff=0.05).shift(UP * 0.15 * (font_size/48))
            return VGroup(main, sub)
        # ---------------------------------------------------------
        # 1. Setup Input h_t (Bottom Center)
        # ---------------------------------------------------------
        # Create h_t label and box
        h_t_label = get_subscript_text("h", "t", color=BLUE)
        h_t_box = SurroundingRectangle(h_t_label, color=BLUE, buff=0.3)
        h_t_group = VGroup(h_t_box, h_t_label).to_edge(DOWN, buff=1.0)
        # Fade in input
        self.play(FadeIn(h_t_group))
        self.wait(0.5)
        # ---------------------------------------------------------
        # 2. Establish Context: The "Problem" with Compression
        # ---------------------------------------------------------
        # Narration: "However, compressing position information degrades performance."
        # Left Path: Content Compression (Existing/Implied)
        content_box = Rectangle(height=1.2, width=2.5, color=GREY)
        content_text = Text("Compression", font_size=24, color=GREY)
        content_node = VGroup(content_box, content_text).move_to(LEFT * 3.5)
        arrow_content = Arrow(start=h_t_group.get_top(), end=content_node.get_bottom(), color=GREY)
        # Output of compression (Content Key placeholder)
        c_k_label = get_subscript_text("c", "K", color=GREY, font_size=36)
        c_k_box = Square(side_length=1.0, color=GREY).next_to(content_node, UP, buff=1.5)
        c_k_label.move_to(c_k_box)
        arrow_content_out = Arrow(content_node.get_top(), c_k_box.get_bottom(), color=GREY)
        self.play(
            Create(arrow_content),
            FadeIn(content_node),
            run_time=1.5
        )
        # Show degradation symbol (Red X) to visualize "degrades performance"
        degrade_x = Text("X", color=RED, font_size=60).move_to(content_node.get_center())
        pos_lost_text = Text("Position Lost", color=RED, font_size=20).next_to(content_node, DOWN)
        self.play(
            FadeIn(degrade_x),
            Write(pos_lost_text),
            run_time=1.5
        )
        self.wait(0.5)
        # ---------------------------------------------------------
        # 3. The Solution: Parallel Path (RoPE)
        # ---------------------------------------------------------
        # Narration: "DeepSeek-V3 employs a 'Decoupled Rotary Positional Embedding' strategy."
        title = Text("Decoupled Rotary Positional Embedding", font_size=36, color=YELLOW)
        title.to_edge(UP)
        # Clear the error visualization, dim the content path
        self.play(
            Write(title),
            FadeOut(degrade_x),
            FadeOut(pos_lost_text),
            content_node.animate.set_opacity(0.5),
            arrow_content.animate.set_opacity(0.5),
            run_time=2
        )
        # Narration: "We process positional data in a separate, parallel path..."
        # Right Path: W_KR Matrix
        w_kr_box = Rectangle(height=1.2, width=2.5, color=GREEN)
        w_kr_label = get_subscript_text("W", "KR", color=GREEN, font_size=36)
        w_kr_node = VGroup(w_kr_box, w_kr_label).move_to(RIGHT * 3.5)
        arrow_pos = Arrow(start=h_t_group.get_top(), end=w_kr_node.get_bottom(), color=GREEN)
        self.play(
            Create(arrow_pos),
            FadeIn(w_kr_node),
            run_time=1.5
        )
        # ---------------------------------------------------------
        # 4. RoPE Animation (Rotation)
        # ---------------------------------------------------------
        # Narration: "...creating a distinct 'RoPE Key' that carries the sequence order independently."
        # Visualization: A vector in a circle rotating
        rope_center = w_kr_node.get_top() + UP * 2.0
        # Circle and Axes to represent the embedding space
        rope_circle = Circle(radius=1.0, color=WHITE, stroke_opacity=0.4).move_to(rope_center)
        rope_axes = VGroup(
            Line(rope_circle.get_left(), rope_circle.get_right(), color=GREY, stroke_width=2),
            Line(rope_circle.get_bottom(), rope_circle.get_top(), color=GREY, stroke_width=2)
        )
        arrow_to_rope = Arrow(w_kr_node.get_top(), rope_circle.get_bottom(), color=GREEN, buff=0.1)
        # The vector to rotate
        # Start at angle 0 (Right)
        vec_start = rope_center
        vec_end = rope_center + RIGHT * 0.8
        rot_arrow = Arrow(vec_start, vec_end, buff=0, color=YELLOW, max_tip_length_to_length_ratio=0.2)
        # Label for the RoPE Key
        k_r_label = get_subscript_text("k", "R", color=YELLOW, font_size=36)
        k_r_label.next_to(rope_circle, RIGHT)
        self.play(
            Create(arrow_to_rope),
            FadeIn(rope_circle),
            FadeIn(rope_axes),
            run_time=1
        )
        self.play(GrowArrow(rot_arrow), run_time=0.5)
        # Perform Rotation Animation
        # Rotate 90 degrees (PI/2) to visualize "Rotary" embedding
        self.play(
            Rotate(rot_arrow, angle=PI/2, about_point=rope_center),
            run_time=2.0,
            rate_func=smooth
        )
        self.play(Write(k_r_label), run_time=1)
        # ---------------------------------------------------------
        # 5. Final Contrast
        # ---------------------------------------------------------
        # Show the content key output fully now to contrast the two parallel paths
        self.play(
            Create(arrow_content_out),
            FadeIn(c_k_box),
            FadeIn(c_k_label),
            content_node.animate.set_opacity(1),
            arrow_content.animate.set_opacity(1),
            run_time=1.5
        )
        # Highlight the independence of the RoPE path
        rope_group = VGroup(w_kr_node, rope_circle, k_r_label, arrow_pos, arrow_to_rope)
        self.play(
            Indicate(rope_group, color=YELLOW, scale_factor=1.05),
            run_time=1.5
        )
        self.wait(2)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 17.924
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
