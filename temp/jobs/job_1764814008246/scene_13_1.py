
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
        # 1. Setup Objects and Styles
        # ---------------------------
        # Vector for 2.5D depth effect
        depth_vec = UP * 0.3 + RIGHT * 0.3
        # Colors
        color_active_mha = BLUE
        color_dim = GREY
        color_active_ff = TEAL
        color_highlight = YELLOW
        # --- Multi-Head Attention Block (Bottom) ---
        # Main face
        mha_rect = Rectangle(width=5, height=1.5, color=color_active_mha, fill_color=color_active_mha, fill_opacity=0.5)
        mha_rect.move_to(DOWN * 1.5)
        # 3D side/top faces
        mha_corners = mha_rect.get_vertices() # UL, DL, DR, UR
        mha_side = Polygon(
            mha_corners[3], mha_corners[3] + depth_vec, 
            mha_corners[2] + depth_vec, mha_corners[2],
            color=color_active_mha, fill_color=color_active_mha, fill_opacity=0.3, stroke_width=1
        )
        mha_top = Polygon(
            mha_corners[0], mha_corners[0] + depth_vec,
            mha_corners[3] + depth_vec, mha_corners[3],
            color=color_active_mha, fill_color=color_active_mha, fill_opacity=0.3, stroke_width=1
        )
        mha_label = Text("Multi-Head Attention", font_size=24, color=WHITE).move_to(mha_rect.get_center())
        # Grouping
        mha_group = VGroup(mha_side, mha_top, mha_rect, mha_label)
        # --- Feed Forward Block (Top) ---
        # Initially dim (Grey)
        ff_rect = Rectangle(width=5, height=1.5, color=color_dim, fill_color=color_dim, fill_opacity=0.2)
        ff_rect.move_to(UP * 1.5)
        # 3D side/top faces
        ff_corners = ff_rect.get_vertices()
        ff_side = Polygon(
            ff_corners[3], ff_corners[3] + depth_vec, 
            ff_corners[2] + depth_vec, ff_corners[2],
            color=color_dim, fill_color=color_dim, fill_opacity=0.1, stroke_width=1
        )
        ff_top = Polygon(
            ff_corners[0], ff_corners[0] + depth_vec,
            ff_corners[3] + depth_vec, ff_corners[3],
            color=color_dim, fill_color=color_dim, fill_opacity=0.1, stroke_width=1
        )
        ff_label = Text("Feed Forward", font_size=24, color=GREY_A).move_to(ff_rect.get_center())
        # Grouping
        ff_group = VGroup(ff_side, ff_top, ff_rect, ff_label)
        # --- Connecting Elements ---
        arrow = Arrow(start=mha_rect.get_top(), end=ff_rect.get_bottom(), buff=0.1, color=GREY)
        # Frame for context (Encoder Block)
        frame_rect = Rectangle(width=7, height=6.5, color=WHITE, stroke_opacity=0.3)
        frame_rect.move_to(ORIGIN)
        frame_label = Text("Encoder Block", font_size=20, color=GREY).next_to(frame_rect.get_top(), DOWN, buff=0.2)
        frame_group = VGroup(frame_rect, frame_label)
        # 2. Animation Sequence
        # ---------------------
        # Initial State: Show structure, MHA is active
        self.play(
            FadeIn(frame_group),
            FadeIn(mha_group),
            FadeIn(ff_group),
            Create(arrow),
            run_time=2
        )
        self.wait(1)
        # Narration: "After the attention mechanism analyzes..."
        # Animation: MHA dims out
        self.play(
            mha_rect.animate.set_color(color_dim).set_fill(opacity=0.2),
            mha_side.animate.set_color(color_dim).set_fill(opacity=0.1),
            mha_top.animate.set_color(color_dim).set_fill(opacity=0.1),
            mha_label.animate.set_color(GREY_B),
            run_time=2
        )
        # Narration: "...the data moves to the Position-wise Feed-Forward Network."
        # Animation: Data dots flow up
        data_dots = VGroup(*[Dot(color=color_highlight, radius=0.08) for _ in range(5)])
        data_dots.arrange(RIGHT, buff=0.5)
        data_dots.move_to(mha_rect.get_center())
        self.play(FadeIn(data_dots, scale=0.5), run_time=0.5)
        self.play(
            data_dots.animate.move_to(ff_rect.get_center()),
            run_time=1.5,
            rate_func=linear
        )
        self.play(FadeOut(data_dots), run_time=0.5)
        # Narration: (Focus shifts to FF)
        # Animation: FF lights up (Active Color)
        self.play(
            ff_rect.animate.set_color(color_active_ff).set_fill(opacity=0.6),
            ff_side.animate.set_color(color_active_ff).set_fill(opacity=0.4),
            ff_top.animate.set_color(color_active_ff).set_fill(opacity=0.4),
            ff_label.animate.set_color(WHITE),
            arrow.animate.set_color(WHITE),
            run_time=1.5
        )
        # Narration: "This sub-layer is present in every single encoder..."
        # Animation: FF Block pulses/glows to emphasize importance
        self.play(
            Indicate(ff_rect, color=color_highlight, scale_factor=1.05),
            Indicate(ff_label, color=color_highlight, scale_factor=1.05),
            run_time=2
        )
        # Hold for narration to finish
        self.wait(3)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 14.036
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
