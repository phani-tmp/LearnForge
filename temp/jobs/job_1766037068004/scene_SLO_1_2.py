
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
        # Scene 1: Visualizing the Shift from Bulky KV Caches to Low-Rank Joint Compression (c_KV) - Part 2
        # 1. Setup Visual Styles
        # Blue-glowing aesthetic background (implied by objects, scene background is default black)
        # Input Vector h_t (Teal/Blue)
        input_squares = VGroup(*[
            Square(side_length=0.3, fill_color=TEAL, fill_opacity=0.9, stroke_width=1, stroke_color=WHITE)
            for _ in range(8)
        ]).arrange(DOWN, buff=0.05)
        input_label = Text("h_t", font_size=32, color=TEAL).next_to(input_squares, UP, buff=0.2)
        input_vector = VGroup(input_squares, input_label).move_to(LEFT * 4.5)
        # Funnel / W_DKV Matrix (Blue/Grey)
        # Creating a trapezoid shape to represent down-projection
        funnel_body = Polygon(
            [-1, 1.5, 0], [-1, -1.5, 0], [1, -0.5, 0], [1, 0.5, 0],
            color=BLUE_D, fill_color=BLUE_E, fill_opacity=0.4, stroke_width=2
        )
        funnel_lines = VGroup(*[
            Line(start=[-1, y, 0], end=[1, y*0.33, 0], color=BLUE_A, stroke_opacity=0.3)
            for y in [-1.2, -0.6, 0, 0.6, 1.2]
        ])
        funnel_label_top = Text("W_DKV", font_size=28, color=BLUE_B).next_to(funnel_body, UP, buff=0.2)
        funnel_label_sub = Text("Down-projection", font_size=20, color=GREY).next_to(funnel_body, DOWN, buff=0.2)
        funnel_group = VGroup(funnel_body, funnel_lines, funnel_label_top, funnel_label_sub).move_to(LEFT * 0.5)
        # Output Compressed Node c_KV (Purple/Glowing)
        # Using concentric circles for glow effect
        core_node = Circle(radius=0.25, fill_color=PURPLE, fill_opacity=1, stroke_color=WHITE, stroke_width=2)
        glow_1 = Circle(radius=0.4, fill_color=PURPLE, fill_opacity=0.4, stroke_width=0)
        glow_2 = Circle(radius=0.6, fill_color=PURPLE, fill_opacity=0.2, stroke_width=0)
        compressed_node_visual = VGroup(glow_2, glow_1, core_node)
        # Constructing the c_KV label manually for subscripts
        c_txt = Text("c", font_size=36, color=PURPLE)
        kv_txt = Text("KV", font_size=24, color=PURPLE).next_to(c_txt, DR, buff=0.02).shift(UP * 0.1)
        output_label = VGroup(c_txt, kv_txt).next_to(compressed_node_visual, UP, buff=0.3)
        output_group = VGroup(compressed_node_visual, output_label).move_to(RIGHT * 3.5)
        # Equation Construction: c_KV = W_DKV h_t
        eq_c = Text("c", font_size=42, color=PURPLE)
        eq_kv = Text("KV", font_size=28, color=PURPLE).next_to(eq_c, DR, buff=0.02).shift(UP * 0.1)
        eq_lhs = VGroup(eq_c, eq_kv)
        eq_equals = Text("=", font_size=42, color=WHITE)
        eq_w = Text("W_DKV", font_size=42, color=BLUE)
        eq_h = Text("h_t", font_size=42, color=TEAL)
        equation_group = VGroup(eq_lhs, eq_equals, eq_w, eq_h).arrange(RIGHT, buff=0.25)
        equation_group.to_edge(DOWN, buff=1.0)
        # 2. Animation Sequence (Total ~17s)
        # Phase 1: Intro (3s)
        self.play(
            FadeIn(input_vector, shift=RIGHT),
            Create(funnel_group),
            run_time=2.0
        )
        self.wait(1.0)
        # Phase 2: Compression Flow (6s)
        # Animate a copy of the vector moving into the funnel and shrinking
        vector_copy = input_squares.copy()
        # Move to entrance
        self.play(
            vector_copy.animate.move_to(funnel_body.get_left() + RIGHT * 0.2),
            run_time=1.5,
            rate_func=smooth
        )
        # Squeeze through funnel (Transform into a small bar)
        compressed_bar = Rectangle(height=1.0, width=0.1, fill_color=PURPLE).move_to(funnel_body.get_right())
        self.play(
            Transform(vector_copy, compressed_bar),
            run_time=1.5
        )
        # Emerge as the glowing node
        self.play(
            ReplacementTransform(vector_copy, compressed_node_visual),
            FadeIn(output_label, shift=UP),
            run_time=1.5
        )
        # Pulse the node to show it's "dense"
        self.play(
            core_node.animate.scale(1.2),
            glow_1.animate.scale(1.1),
            run_time=0.5
        )
        self.play(
            core_node.animate.scale(1/1.2),
            glow_1.animate.scale(1/1.1),
            run_time=0.5
        )
        self.wait(0.5)
        # Phase 3: The Equation (5s)
        # Subtly write the equation below
        self.play(
            Write(equation_group),
            run_time=2.5
        )
        # Highlight the connection
        # Draw lines indicating the mapping in the equation
        line_w = Line(funnel_label_top.get_bottom(), eq_w.get_top(), color=BLUE_B, stroke_opacity=0.5)
        line_c = Line(output_label.get_bottom(), eq_lhs.get_top(), color=PURPLE_B, stroke_opacity=0.5)
        self.play(
            Create(line_w),
            Create(line_c),
            run_time=1.5
        )
        self.wait(1.0)
        # Phase 4: Conclusion/Hold (3.25s)
        # Clean up connecting lines and pulse the result one last time
        self.play(
            FadeOut(line_w),
            FadeOut(line_c),
            run_time=1.0
        )
        self.play(
            Indicate(output_group, color=PURPLE),
            Indicate(eq_lhs, color=PURPLE),
            run_time=1.5
        )
        self.wait(0.752)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 17.252
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
