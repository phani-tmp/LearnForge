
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
        def create_grid_rect(rows, cols, color, width=0.5, height=0.5):
            """Helper to create a grid look for matrices/vectors"""
            group = VGroup()
            total_width = cols * width
            total_height = rows * height
            # Background rect
            bg = Rectangle(width=total_width, height=total_height, color=color, fill_opacity=0.2)
            group.add(bg)
            # Grid lines
            for i in range(1, rows):
                line = Line(
                    start=bg.get_corner(UL) + DOWN * i * height,
                    end=bg.get_corner(UR) + DOWN * i * height,
                    color=color, stroke_width=2
                )
                group.add(line)
            for j in range(1, cols):
                line = Line(
                    start=bg.get_corner(UL) + RIGHT * j * width,
                    end=bg.get_corner(DL) + RIGHT * j * width,
                    color=color, stroke_width=2
                )
                group.add(line)
            return group
        scene_time = 17.0
        # Setup scene
        # Scene 5: The Compressed Cache Strategy - Part 7
        # Absorbed Matrix Multiplication
        # 1. Text Title
        title = Text("Absorbed Matrix Multiplication", font_size=40, color=WHITE).to_edge(UP)
        write_title = Write(title)
        self.play(write_title, run_time=1.5)
        # 2. Create Elements
        # Dimensions
        vec_h = 2.0
        vec_w = 0.6
        mat_s = 2.0
        # Query Vector (q) - Left
        q_geo = create_grid_rect(4, 1, BLUE, width=vec_w, height=vec_h/4)
        q_label = Text("q", font_size=24, color=BLUE).next_to(q_geo, UP)
        q_group = VGroup(q_geo, q_label).move_to(LEFT * 4.5)
        # Latent Vector (c_KV) - Middle Right
        c_geo = create_grid_rect(4, 1, GREEN, width=vec_w, height=vec_h/4)
        c_label = Text("c_KV", font_size=24, color=GREEN).next_to(c_geo, UP)
        c_group = VGroup(c_geo, c_label).move_to(RIGHT * 1)
        # Up-Projection Matrix (W_UK) - Initially positioning for the "old" way
        # In old way: c_KV * W_UK -> k. So W_UK is to the right of c_KV roughly
        w_geo = create_grid_rect(4, 4, YELLOW, width=mat_s/4, height=mat_s/4)
        w_label = Text("W_UK", font_size=24, color=YELLOW).next_to(w_geo, UP)
        w_group = VGroup(w_geo, w_label).next_to(c_group, RIGHT, buff=0.5)
        # Expanded Key (k) - Ghostly - Far Right
        k_geo = create_grid_rect(4, 1, GREY, width=vec_w, height=vec_h/4)
        k_geo.set_opacity(0.3)
        k_label = Text("k (Expanded)", font_size=20, color=GREY).next_to(k_geo, UP)
        k_group = VGroup(k_geo, k_label).next_to(w_group, RIGHT, buff=1.0)
        # Arrows for the "Old Way"
        arrow_c_w = Arrow(c_group.get_right(), w_group.get_left(), color=GREY, buff=0.1)
        arrow_w_k = Arrow(w_group.get_right(), k_group.get_left(), color=GREY, buff=0.1)
        # Arrow indicating Score calc from q and k
        score_line_q = Line(q_group.get_right(), k_group.get_left() + UP*2, color=GREY).set_opacity(0) # Invisible guide
        # Display Initial State
        self.play(
            FadeIn(q_group),
            FadeIn(c_group),
            FadeIn(w_group),
            FadeIn(k_group),
            Create(arrow_c_w),
            Create(arrow_w_k),
            run_time=2.0
        )
        # Narration: "To further reduce floating-point operations..."
        # Action: Ghostly keys disappear
        self.play(
            FadeOut(k_group),
            FadeOut(arrow_w_k),
            FadeOut(arrow_c_w),
            run_time=1.5
        )
        # Narration: "Instead, the Up-Projection matrix is merged directly into the query..."
        # Action: W_UK moves from Right side to Left side (next to q)
        # We need to move W_UK to be between Q and C_KV, but specifically attached to Q
        target_w_pos = q_group.get_right() + RIGHT * 1.5 + DOWN * 0.1 # Slight adjustment
        self.play(
            w_group.animate.move_to(target_w_pos),
            run_time=2.5,
            path_arc=1.0 # Arced path to show movement clearly
        )
        # Visual alignment for multiplication: q x W_UK
        plus_sign = Text("×", font_size=30).move_to((q_group.get_right() + w_group.get_left())/2)
        self.play(FadeIn(plus_sign), run_time=0.5)
        # Narration: "...streamlining the attention score computation."
        # Action: Merge Q and W_UK into "Absorbed Query"
        # Create the new merged vector
        abs_geo = create_grid_rect(4, 1, PURPLE, width=vec_w, height=vec_h/4)
        abs_label = Text("q_absorbed", font_size=24, color=PURPLE).next_to(abs_geo, UP)
        abs_group = VGroup(abs_geo, abs_label).move_to((q_group.get_center() + w_group.get_center())/2)
        self.play(
            ReplacementTransform(VGroup(q_group, w_group, plus_sign), abs_group),
            run_time=2.5
        )
        # Now show Score calculation: Abs_Query x c_KV
        # Create Score box
        score_box = Square(side_length=1.0, color=RED, fill_opacity=0.2).move_to(DOWN * 2.5)
        score_text = Text("Score", font_size=24, color=RED).move_to(score_box.get_center())
        score_group = VGroup(score_box, score_text)
        # Lines connecting to score
        line_abs = Line(abs_group.get_bottom(), score_group.get_top(), color=PURPLE)
        line_kv = Line(c_group.get_bottom(), score_group.get_top(), color=GREEN)
        self.play(
            Create(score_group),
            Create(line_abs),
            Create(line_kv),
            run_time=2.0
        )
        # Highlight the efficiency
        # Show a flash around the direct path
        self.play(
            Indicate(abs_group, color=PURPLE),
            Indicate(c_group, color=GREEN),
            run_time=1.5
        )
        # Final hold to sync time
        self.wait(3.0)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 16.988
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
