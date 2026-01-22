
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

class MyScene(ThreeDScene):
    def construct(self):
        # NO HEADER - Handled by UI
        
        # --- PREMIUM STYLE CONFIG ---
        self.camera.background_color = "#0f172a" # Dark Slate (SaaS Look)
        Text.set_default(font="Arial", color=WHITE) # Sans-Serif Default
        
        # Style Constants (Available to AI)
        PRIMARY = "#3b82f6"   # Vibrant Blue
        SECONDARY = "#10b981" # Emerald Green
        ACCENT = "#8b5cf6"    # Violet
        TEXT_COLOR = "#f8fafc" # Off-white

        
        # Main Content
                # Set up the scene elements
        # 1. The "Latent Vector" (Compressed Seed)
        latent_label = MathTex(r"\mathbf{c}_{KV}", color=YELLOW).scale(0.8)
        latent_box = RoundedRectangle(corner_radius=0.2, height=1.2, width=0.8, color=YELLOW)
        latent_group = VGroup(latent_box, latent_label).move_to(ORIGIN)
        # 2. The Up-Projection Matrix
        up_proj_label = MathTex(r"W_{UP}", color=BLUE)
        up_proj_box = Square(side_length=1.5, color=BLUE)
        up_proj_group = VGroup(up_proj_box, up_proj_label).next_to(latent_group, RIGHT, buff=2).set_opacity(0)
        # 3. The Holographic Heads (Expanded Data)
        # Creating a grid of matrices to represent the "Full Heads"
        # Using MathTex for matrix representation
        head_1 = MathTex(r"\begin{bmatrix} h_{1,1} & h_{1,2} \\ h_{1,3} & h_{1,4} \end{bmatrix}", color=TEAL).scale(0.6)
        head_2 = MathTex(r"\begin{bmatrix} h_{2,1} & h_{2,2} \\ h_{2,3} & h_{2,4} \end{bmatrix}", color=TEAL).scale(0.6)
        head_3 = MathTex(r"\begin{bmatrix} h_{3,1} & h_{3,2} \\ h_{3,3} & h_{3,4} \end{bmatrix}", color=TEAL).scale(0.6)
        head_4 = MathTex(r"\begin{bmatrix} h_{4,1} & h_{4,2} \\ h_{4,3} & h_{4,4} \end{bmatrix}", color=TEAL).scale(0.6)
        heads_group = VGroup(head_1, head_2, head_3, head_4).arrange(RIGHT, buff=0.5)
        heads_group.move_to(UP * 1.5)
        heads_container = DashedVMobject(Rectangle(width=8, height=2.5, color=TEAL), num_dashes=30)
        heads_container.move_to(heads_group.get_center())
        full_hologram = VGroup(heads_container, heads_group).set_opacity(0.7) # Semi-transparent for hologram effect
        # 4. Calculation Visuals (Lightning/Math)
        calc_text = MathTex(r"\text{Attention}(Q, K, V)", color=WHITE).scale(0.8).next_to(heads_container, UP)
        lightning_points = [
            heads_container.get_corner(DL) + RIGHT*0.5,
            heads_container.get_center() + UP*0.5,
            heads_container.get_corner(DR) + LEFT*0.5,
            heads_container.get_center() + DOWN*0.5,
            heads_container.get_corner(DL) + RIGHT*0.5
        ]
        lightning = VMobject().set_points_as_corners(lightning_points).set_color(GOLD).set_stroke(width=4)
        # ANIMATION SEQUENCE (Total ~21s)
        # Phase 1: Intro (0s - 3s)
        # Show the tiny compressed vector
        self.play(Create(latent_group), run_time=1.5, rate_func=linear)
        self.wait(1.5)
        # Phase 2: The Setup for Expansion (3s - 7s)
        # Move latent vector down and show Up-Projection matrix
        self.play(
            latent_group.animate.to_edge(DOWN).shift(UP),
            FadeIn(up_proj_group, shift=DOWN),
            run_time=2,
            rate_func=smooth
        )
        projection_lines = VGroup()
        for head in heads_group:
            line = Line(start=up_proj_group.get_top(), end=head.get_bottom(), color=BLUE_A).set_stroke(opacity=0.5)
            projection_lines.add(line)
        self.wait(2)
        # Phase 3: Holographic Expansion (7s - 12s)
        # "Temporarily expands that tiny latent vector"
        # Animate rays shooting up from the Up-Projection matrix to form the heads
        self.play(
            Create(projection_lines),
            run_time=1.5,
            rate_func=linear
        )
        self.play(
            FadeIn(full_hologram),
            run_time=1.5,
            rate_func=smooth
        )
        self.play(
            full_hologram.animate.set_opacity(1), # Fully materialize briefly
            run_time=2
        )
        # Phase 4: Doing the Math (12s - 16s)
        # "Does the math"
        self.play(Write(calc_text), run_time=1)
        self.play(Create(lightning), run_time=0.5) # Flash
        self.play(FadeOut(lightning), run_time=0.5)
        self.play(
            heads_group.animate.set_color(YELLOW), # Highlight activation
            run_time=1
        )
        self.wait(1)
        # Phase 5: Cleanup/Efficiency (16s - 21s)
        # "Discards the heavy expanded version"
        # The hologram vanishes, lines retract, leaving only the seed
        self.play(
            FadeOut(full_hologram),
            FadeOut(calc_text),
            FadeOut(projection_lines),
            FadeOut(up_proj_group),
            latent_group.animate.move_to(ORIGIN), # Return seed to center
            run_time=3,
            rate_func=smooth
        )
        # Final hold to fill time
        self.wait(2.236)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 21.236
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
