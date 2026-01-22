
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
        # Scene 1: Visualizing the Standard Transformer Attention Block and KV Cache Constraints - Part 5
        # Duration: ~13.1 seconds
        # 1. Create Query vector 'q' (Left) - High dimensional
        # 2. Create Compressed Key 'c_KV' (Right) - Low dimensional
        # 3. Create Up-Projection Matrix 'W_UK' (Ghost/Transparent)
        # 4. Animate Up-Projection: c_KV expands via W_UK to match q's height
        # Setup objects
        # Q Vector: 6 units high
        q_squares = VGroup(*[
            Square(side_length=0.5).set_stroke(color=BLUE, width=2).set_fill(color=BLUE, opacity=0.3)
            for _ in range(6)
        ]).arrange(DOWN, buff=0).move_to(LEFT * 4)
        q_label = Text("q", font_size=40, color=BLUE).next_to(q_squares, UP, buff=0.3)
        q_group = VGroup(q_squares, q_label)
        # Compressed Key Vector: 2 units high
        c_squares = VGroup(*[
            Square(side_length=0.5).set_stroke(color=GREEN, width=2).set_fill(color=GREEN, opacity=0.5)
            for _ in range(2)
        ]).arrange(DOWN, buff=0).move_to(RIGHT * 3)
        # Label for c_KV using Text objects for subscripts
        c_text = Text("c", font_size=40, color=GREEN)
        kv_text = Text("KV", font_size=24, color=GREEN).next_to(c_text, DR, buff=0.05).shift(UP * 0.1)
        c_label = VGroup(c_text, kv_text).next_to(c_squares, UP, buff=0.3)
        c_group = VGroup(c_squares, c_label)
        # Ghost Matrix W_UK: 6 rows, 2 columns (Mapping 2 -> 6)
        # Positioned to the left of c_squares to imply Matrix * Vector multiplication
        w_matrix_squares = VGroup()
        for r in range(6):
            row = VGroup()
            for c in range(2):
                sq = Square(side_length=0.5).set_stroke(color=YELLOW, width=1)
                sq.set_fill(color=YELLOW, opacity=0.2) # Ghostly
                row.add(sq)
            row.arrange(RIGHT, buff=0)
            w_matrix_squares.add(row)
        w_matrix_squares.arrange(DOWN, buff=0).next_to(c_squares, LEFT, buff=0.5)
        # Label for W_UK
        w_text = Text("W", font_size=40, color=YELLOW)
        uk_text = Text("UK", font_size=24, color=YELLOW).next_to(w_text, DR, buff=0.05).shift(UP * 0.1)
        w_label = VGroup(w_text, uk_text).next_to(w_matrix_squares, UP, buff=0.3)
        w_group = VGroup(w_matrix_squares, w_label)
        # Reconstructed Key (Target): 6 units high, same position as C but expanded
        k_recon_squares = VGroup(*[
            Square(side_length=0.5).set_stroke(color=TEAL, width=2).set_fill(color=TEAL, opacity=0.5)
            for _ in range(6)
        ]).arrange(DOWN, buff=0).move_to(c_squares.get_center())
        # Label for Reconstructed Key
        k_recon_text = Text("K", font_size=40, color=TEAL)
        recon_sub = Text("recon", font_size=20, color=TEAL).next_to(k_recon_text, DR, buff=0.05).shift(UP * 0.1)
        k_recon_label = VGroup(k_recon_text, recon_sub).next_to(k_recon_squares, UP, buff=0.3)
        # Title Text
        title_text = Text("Absorbed Matrix Multiplication", font_size=36, color=WHITE).to_edge(UP, buff=0.5)
        # Dimension indicators
        dim_line_q = DashedLine(
            start=q_squares.get_top() + LEFT*0.4, 
            end=q_squares.get_bottom() + LEFT*0.4, 
            color=GREY
        )
        dim_text_q = Text("d", font_size=24, color=GREY).next_to(dim_line_q, LEFT, buff=0.1)
        dim_line_c = DashedLine(
            start=c_squares.get_top() + RIGHT*0.4, 
            end=c_squares.get_bottom() + RIGHT*0.4, 
            color=GREY
        )
        dim_text_c = Text("d_low", font_size=24, color=GREY).next_to(dim_line_c, RIGHT, buff=0.1)
        # ANIMATION SEQUENCE
        # 1. Intro: Show Q and compressed C_KV (2s)
        self.play(
            Write(title_text),
            FadeIn(q_group),
            FadeIn(dim_line_q), FadeIn(dim_text_q),
            run_time=1.5
        )
        self.play(
            FadeIn(c_group),
            FadeIn(dim_line_c), FadeIn(dim_text_c),
            run_time=1.5
        )
        # 2. Show Up-Projection Matrix W_UK (Ghost) (3s)
        # Narration: "Normally, we would up-project the latent vector..."
        self.play(
            FadeIn(w_group, shift=RIGHT),
            # Shift C slightly right to make room if needed, but layout is fixed
            run_time=2.0
        )
        self.wait(1.0)
        # 3. Perform Multiplication / Expansion (4s)
        # Narration: "...back to full size using matrix W-U-K to match the Queries."
        # Visual: W_UK absorbs into C_KV, C_KV expands to K_recon
        self.play(
            FadeOut(dim_line_c), FadeOut(dim_text_c), # Remove old dimension label
            ReplacementTransform(VGroup(c_squares, w_matrix_squares), k_recon_squares),
            ReplacementTransform(VGroup(c_label, w_label), k_recon_label),
            run_time=3.0
        )
        # 4. Highlight dimension match (2.6s)
        # Draw lines connecting top and bottom of Q to K_recon to show they match
        match_line_top = DashedLine(q_squares.get_top(), k_recon_squares.get_top(), color=YELLOW)
        match_line_bottom = DashedLine(q_squares.get_bottom(), k_recon_squares.get_bottom(), color=YELLOW)
        self.play(
            Create(match_line_top),
            Create(match_line_bottom),
            k_recon_squares.animate.set_color(YELLOW),
            run_time=1.5
        )
        self.wait(1.1)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 13.1
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
