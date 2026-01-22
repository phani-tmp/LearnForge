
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
        # Scene 3: Attention Calculation and Up-Projections (W_UQ, W_UK) within the MLA Mechanism - Part 5
        # Duration: ~14 seconds
        # 1. Setup Split Screen
        separator = Line(UP * 3.5, DOWN * 3.5, color=GREY)
        left_title = Text("Standard KV Cache", font_size=32, color=RED).move_to(UP * 3 + LEFT * 3.5)
        right_title = Text("MLA Mechanism", font_size=32, color=GREEN).move_to(UP * 3 + RIGHT * 3.5)
        self.play(Create(separator), Write(left_title), Write(right_title), run_time=1.5)
        # --- LEFT SIDE: The Heavy/Bulky Memory ---
        # Create a stack of "bulky" blocks to represent full KV cache
        block_config = {"height": 0.6, "width": 2.5, "fill_opacity": 0.8, "stroke_color": WHITE}
        blocks = VGroup()
        for i in range(5):
            rect = Rectangle(**block_config, color=RED_E)
            if i == 0:
                rect.move_to(LEFT * 4 + DOWN * 1.5)
            else:
                rect.next_to(blocks[-1], UP, buff=0.1)
            blocks.add(rect)
        # Label for blocks
        blocks_label = Text("Full Matrices", font_size=20, color=RED_A).next_to(blocks, LEFT)
        # Memory Bar Left (Full/Red)
        mem_bar_bg_left = Rectangle(height=4, width=0.5, color=WHITE).move_to(LEFT * 1.5)
        mem_bar_fill_left = Rectangle(height=3.8, width=0.4, color=RED, fill_opacity=1)
        mem_bar_fill_left.move_to(mem_bar_bg_left.get_bottom() + UP * 0.1, aligned_edge=DOWN)
        mem_label_left = Text("VRAM", font_size=18).next_to(mem_bar_bg_left, DOWN)
        left_group = VGroup(blocks, blocks_label, mem_bar_bg_left, mem_bar_fill_left, mem_label_left)
        self.play(
            FadeIn(blocks, shift=UP),
            Write(blocks_label),
            Create(mem_bar_bg_left),
            GrowFromEdge(mem_bar_fill_left, DOWN),
            FadeIn(mem_label_left),
            run_time=3.0
        )
        # --- RIGHT SIDE: The Efficient MLA ---
        # Create the two small glowing nodes
        node_radius = 0.4
        c_kv_node = Circle(radius=node_radius, color=BLUE, fill_opacity=0.5).move_to(RIGHT * 3.5 + UP * 0.5)
        k_r_node = Circle(radius=node_radius, color=TEAL, fill_opacity=0.5).next_to(c_kv_node, DOWN, buff=0.5)
        c_kv_text = Text("c_KV", font_size=24).move_to(c_kv_node.get_center())
        k_r_text = Text("k_R", font_size=24).move_to(k_r_node.get_center())
        # Glow effects (concentric circles fading out)
        glow_c = Circle(radius=0.6, color=BLUE_A, stroke_opacity=0.5, stroke_width=4).move_to(c_kv_node)
        glow_k = Circle(radius=0.6, color=TEAL_A, stroke_opacity=0.5, stroke_width=4).move_to(k_r_node)
        nodes_group = VGroup(c_kv_node, k_r_node, c_kv_text, k_r_text, glow_c, glow_k)
        # Memory Bar Right (Low/Green)
        mem_bar_bg_right = Rectangle(height=4, width=0.5, color=WHITE).move_to(RIGHT * 5.5)
        # Start full (ghost) then drop, or just grow to low level. 
        # Plan: Show it dropping from high to low to emphasize reduction.
        mem_bar_fill_right_start = Rectangle(height=3.8, width=0.4, color=RED, fill_opacity=0.5).move_to(mem_bar_bg_right.get_bottom() + UP * 0.1, aligned_edge=DOWN)
        mem_bar_fill_right_end = Rectangle(height=0.5, width=0.4, color=GREEN, fill_opacity=1).move_to(mem_bar_bg_right.get_bottom() + UP * 0.1, aligned_edge=DOWN)
        mem_label_right = Text("VRAM", font_size=18).next_to(mem_bar_bg_right, DOWN)
        # Animation: Reveal nodes
        self.play(
            FadeIn(nodes_group, scale=0.5),
            run_time=2.0
        )
        # Animation: Memory Bar Drop
        self.play(
            Create(mem_bar_bg_right),
            FadeIn(mem_bar_fill_right_start),
            FadeIn(mem_label_right),
            run_time=1.0
        )
        # Transform the high red bar on right to low green bar
        self.play(
            Transform(mem_bar_fill_right_start, mem_bar_fill_right_end),
            Flash(nodes_group, color=YELLOW, flash_radius=1.5), # Highlight the efficiency source
            run_time=2.0
        )
        # --- COMPARISON & CONCLUSION ---
        # Add text explaining the benefit
        efficiency_text = Text("Significantly Reduced Footprint", font_size=28, color=YELLOW)
        efficiency_text.move_to(DOWN * 3)
        # Pulse the right side to show it's "active" but light
        self.play(
            Write(efficiency_text),
            mem_bar_fill_right_start.animate.set_color(GREEN_A), # Pulse color
            Wiggle(nodes_group, scale_value=1.1, rotation_angle=0.05 * PI),
            run_time=2.5
        )
        self.play(
            FadeOut(efficiency_text),
            mem_bar_fill_right_start.animate.set_color(GREEN),
            run_time=1.5
        )
        self.wait(0.4)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 13.964
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
