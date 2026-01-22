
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
        # Scene 7: Final Attention Score Calculation and Output Projection (W_O) - Part 6
        # Focus: Matrix Absorption / Optimization
        # 1. Setup Objects
        # Query Vector (Left)
        query_vec = Rectangle(width=1.0, height=3.5, color=BLUE, fill_opacity=0.5)
        query_label = Text("Q", font_size=36, color=WHITE).move_to(query_vec.get_center())
        query_group = VGroup(query_vec, query_label).move_to(LEFT * 4)
        # Compressed Key (Right)
        # Much smaller to represent compression
        key_comp = Rectangle(width=1.0, height=1.5, color=GREEN, fill_opacity=0.5)
        key_label = Text("K_c", font_size=36, color=WHITE).move_to(key_comp.get_center())
        key_group = VGroup(key_comp, key_label).move_to(RIGHT * 4)
        # Up-Projection Matrix W_UK (Middle-Right initially)
        # Represents the expansion mechanism
        w_matrix = VGroup()
        w_rect = Rectangle(width=2.5, height=2.5, color=YELLOW, fill_opacity=0.3)
        w_grid = VGroup(*[
            Line(w_rect.get_corner(UL) + RIGHT * i * 0.5, w_rect.get_corner(DL) + RIGHT * i * 0.5, stroke_opacity=0.5)
            for i in range(1, 5)
        ])
        w_text = Text("W_UK", font_size=30, color=YELLOW).next_to(w_rect, UP, buff=0.1)
        w_group = VGroup(w_rect, w_grid, w_text).move_to(RIGHT * 1.5)
        # Ghostly Full Key (The thing we avoid)
        full_key_phantom = Rectangle(width=1.0, height=3.5, stroke_color=GREY, stroke_opacity=0.5, fill_opacity=0.0)
        # FIX: Replaced lambda override with set_stroke to avoid TypeError
        full_key_phantom.set_stroke(width=2) 
        full_key_phantom.move_to(RIGHT * 4) # Occupies same space as where expanded key would be
        phantom_label = Text("K_full", font_size=24, color=GREY).next_to(full_key_phantom, UP)
        phantom_group = VGroup(full_key_phantom, phantom_label)
        # 2. Initial Animation (0s - 3s)
        # Show the components
        self.play(
            FadeIn(query_group, shift=UP),
            FadeIn(key_group, shift=UP),
            FadeIn(w_group, shift=UP),
            run_time=2
        )
        self.wait(1)
        # 3. The "Ghostly" Move (3s - 7s)
        # "Instead of expanding the keys first..."
        # Visualize the standard path being bypassed
        standard_arrow = Arrow(key_group.get_left(), w_group.get_right(), color=RED, stroke_opacity=0.5)
        cross_out = Text("✖", color=RED, font_size=60).move_to(standard_arrow.get_center())
        self.play(Create(standard_arrow), FadeIn(phantom_group), run_time=1.5)
        self.play(Write(cross_out), run_time=0.5)
        self.wait(0.5)
        # "...we merge the up-projection matrix directly into the attention calculation..."
        # W_UK becomes ghostly and moves to Q
        self.play(
            FadeOut(standard_arrow),
            FadeOut(cross_out),
            FadeOut(phantom_group),
            w_group.animate.set_opacity(0.5),
            run_time=1
        )
        # Move W_UK across to Q
        self.play(
            w_group.animate.move_to(query_group.get_center()),
            run_time=1.5
        )
        # 4. Absorption Effect (7s - 10s)
        # W_UK merges into Q
        absorption_glow = query_vec.copy().set_color(YELLOW).set_stroke(width=8, opacity=0.8)
        combined_label = Text("Q · W_UK", font_size=28, color=YELLOW).move_to(query_vec.get_center())
        self.play(
            Transform(w_group, absorption_glow),
            ReplacementTransform(query_label, combined_label),
            run_time=1.5
        )
        self.play(FadeOut(absorption_glow), query_vec.animate.set_color(YELLOW), run_time=1)
        # 5. The Optimized Connection (10s - 14s)
        # Direct line from Modified Q to Compressed K
        direct_line = Line(query_group.get_right(), key_group.get_left(), color=BLUE_E, stroke_width=6)
        dot_prod_symbol = Text("·", font_size=80, color=WHITE).move_to(direct_line.get_center()).shift(UP*0.5)
        # Labels
        label_absorption = Text("Matrix Absorption", font_size=32, color=YELLOW).to_edge(UP)
        label_flops = Text("Reduced FLOPs", font_size=32, color=GREEN).next_to(label_absorption, DOWN)
        flop_arrow = Arrow(label_flops.get_bottom(), direct_line.get_center(), color=GREEN, buff=0.2)
        self.play(
            Create(direct_line),
            Write(dot_prod_symbol),
            Write(label_absorption),
            run_time=2
        )
        self.play(
            Write(label_flops),
            Create(flop_arrow),
            run_time=2
        )
        self.wait(0.276)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 14.276
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
