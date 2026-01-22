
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
        # Scene 3: Implementing De-coupled Rotary Positional Embeddings (RoPE) (k^R) - Part 5
        # 1. Setup Objects
        # -----------------
        # Latent Vector c_KV (Small, Grey)
        c_height = 2.0
        c_width = 0.6
        c_rect = Rectangle(height=c_height, width=c_width, color=GREY, fill_opacity=0.5)
        c_char = Text("c", font_size=24)
        c_sub = Text("KV", font_size=16).next_to(c_char, DR, buff=0.05).shift(UP * 0.1)
        c_label = VGroup(c_char, c_sub).move_to(c_rect.get_center())
        c_group = VGroup(c_rect, c_label).move_to(LEFT * 5)
        # Up-projection Matrix W_UK (Grid, Teal)
        w_size = 2.5
        w_frame = Square(side_length=w_size, color=TEAL, fill_opacity=0.2)
        w_grid = VGroup()
        for i in range(1, 4):
            v_line = Line(w_frame.get_corner(DL) + RIGHT * i * w_size/4, w_frame.get_corner(UL) + RIGHT * i * w_size/4)
            h_line = Line(w_frame.get_corner(DL) + UP * i * w_size/4, w_frame.get_corner(DR) + UP * i * w_size/4)
            w_grid.add(v_line, h_line)
        w_grid.set_color(TEAL).set_opacity(0.5)
        w_char = Text("W", font_size=32)
        w_sub = Text("UK", font_size=20).next_to(w_char, DR, buff=0.05).shift(UP * 0.1)
        w_label = VGroup(w_char, w_sub).next_to(w_frame, UP)
        w_group = VGroup(w_frame, w_grid, w_label).move_to(LEFT * 2)
        # Content Key k^C (Tall, Blue) - The result of up-projection
        kc_height = 3.5
        kc_width = 0.6
        kc_rect = Rectangle(height=kc_height, width=kc_width, color=BLUE, fill_opacity=0.6)
        kc_char = Text("k", font_size=24, color=WHITE)
        kc_sup = Text("C", font_size=16, color=WHITE).next_to(kc_char, UR, buff=0.05).shift(DOWN * 0.1)
        kc_label = VGroup(kc_char, kc_sup).move_to(kc_rect.get_center())
        kc_group = VGroup(kc_rect, kc_label) # Position determined during animation
        # Rotary Vector k^R (Tall, Yellow) - Arrives from side
        kr_rect = Rectangle(height=kc_height, width=kc_width, color=YELLOW, fill_opacity=0.6)
        kr_char = Text("k", font_size=24, color=BLACK)
        kr_sup = Text("R", font_size=16, color=BLACK).next_to(kr_char, UR, buff=0.05).shift(DOWN * 0.1)
        kr_label = VGroup(kr_char, kr_sup).move_to(kr_rect.get_center())
        # Add a small curved arrow to indicate rotation
        rot_arrow = Arc(radius=0.25, start_angle=0, angle=PI*1.5, color=BLACK, stroke_width=2).add_tip(tip_length=0.1)
        rot_arrow.move_to(kr_rect.get_top() + UP * 0.4)
        kr_group = VGroup(kr_rect, kr_label, rot_arrow).move_to(RIGHT * 7) # Start off-screen right
        # 2. Animation Sequence
        # ---------------------
        # A. Show Latent Vector (Narr: "During attention calculation...")
        self.play(FadeIn(c_group, shift=RIGHT), run_time=1.0)
        self.wait(0.5)
        # B. Show Matrix and Projection (Narr: "...system reconstructs the full Key...")
        self.play(FadeIn(w_group, shift=DOWN), run_time=1.0)
        self.play(c_group.animate.move_to(w_group.get_center()), run_time=1.0)
        # C. Transformation (Narr: "...up-projected content from the latent vector...")
        # Flash matrix to show operation
        self.play(w_frame.animate.set_stroke(width=6).set_color(WHITE), run_time=0.2)
        self.play(w_frame.animate.set_stroke(width=4).set_color(TEAL), run_time=0.2)
        # Transform c (small) to k^C (tall) and move out
        kc_group.move_to(w_group.get_center())
        self.play(
            ReplacementTransform(c_group, kc_group),
            run_time=0.5
        )
        # Move k^C to its position for concatenation
        target_center = RIGHT * 1.5
        self.play(
            kc_group.animate.move_to(target_center + LEFT * 0.4), # Shift slightly left of center
            FadeOut(w_group),
            run_time=1.2
        )
        # D. Rotary Vector Arrives (Narr: "...and concatenates it with the rotating positional vector.")
        self.play(
            kr_group.animate.move_to(target_center + RIGHT * 0.4), # Shift slightly right of center
            run_time=1.2
        )
        # E. Concatenation Visuals
        # Create a bracket underneath
        bracket_line = Line(
            start=kc_group.get_corner(DL) + DOWN * 0.3,
            end=kr_group.get_corner(DR) + DOWN * 0.3,
            color=WHITE
        )
        bracket_tips = VGroup(
            Line(bracket_line.get_start(), bracket_line.get_start() + UP * 0.15, color=WHITE),
            Line(bracket_line.get_end(), bracket_line.get_end() + UP * 0.15, color=WHITE)
        )
        concat_group = VGroup(bracket_line, bracket_tips)
        # Label: [ k^C ; k^R ]
        l_bracket = Text("[", font_size=36)
        r_bracket = Text("]", font_size=36)
        semi = Text(";", font_size=36)
        # Re-create text labels for the bottom description to ensure cleanliness
        lbl_kc_char = Text("k", font_size=30, color=BLUE)
        lbl_kc_sup = Text("C", font_size=20, color=BLUE).next_to(lbl_kc_char, UR, buff=0.02).shift(DOWN*0.1)
        lbl_kc = VGroup(lbl_kc_char, lbl_kc_sup)
        lbl_kr_char = Text("k", font_size=30, color=YELLOW)
        lbl_kr_sup = Text("R", font_size=20, color=YELLOW).next_to(lbl_kr_char, UR, buff=0.02).shift(DOWN*0.1)
        lbl_kr = VGroup(lbl_kr_char, lbl_kr_sup)
        final_text_group = VGroup(l_bracket, lbl_kc, semi, lbl_kr, r_bracket).arrange(RIGHT, buff=0.1)
        final_text_group.next_to(concat_group, DOWN, buff=0.2)
        self.play(
            Create(concat_group),
            Write(final_text_group),
            run_time=1.5
        )
        # Final pause to sync with narration
        self.wait(2.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 11.204
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
