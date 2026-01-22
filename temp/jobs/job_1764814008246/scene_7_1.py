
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
        # 1. VISUAL SETUP
        # Define colors matching the theme
        C_QUERY = BLUE
        C_KEY = GREEN
        C_VALUE = YELLOW
        C_TEXT = WHITE
        # Create Matrix Visualizations (Rectangles with Labels)
        # These represent the input matrices floating at the top
        box_props = {"height": 1.2, "width": 1.0, "fill_opacity": 0.6}
        # Query Matrix Block
        q_rect = Rectangle(color=C_QUERY, **box_props)
        q_lbl = Text("Q", color=WHITE, font_size=48)
        q_group = VGroup(q_rect, q_lbl).set_z_index(10)
        # Key Matrix Block
        k_rect = Rectangle(color=C_KEY, **box_props)
        k_lbl = Text("K", color=WHITE, font_size=48)
        k_group = VGroup(k_rect, k_lbl).set_z_index(10)
        # Value Matrix Block
        v_rect = Rectangle(color=C_VALUE, **box_props)
        v_lbl = Text("V", color=WHITE, font_size=48)
        v_group = VGroup(v_rect, v_lbl).set_z_index(10)
        # Arrange inputs at the top of the screen
        input_matrices = VGroup(q_group, k_group, v_group).arrange(RIGHT, buff=2.0).to_edge(UP, buff=1.0)
        # Dimension Labels (to appear below matrices)
        dim_style = {"font_size": 24, "color": GREY_B}
        q_dim = Text("seq_len x d_k", **dim_style).next_to(q_group, DOWN, buff=0.2)
        k_dim = Text("seq_len x d_k", **dim_style).next_to(k_group, DOWN, buff=0.2)
        v_dim = Text("seq_len x d_v", **dim_style).next_to(v_group, DOWN, buff=0.2)
        dims = VGroup(q_dim, k_dim, v_dim)
        # 2. EQUATION CONSTRUCTION (Using Text objects, no LaTeX)
        # Formula: Attention(Q, K, V) = softmax( (Q K^T) / sqrt(d_k) ) V
        # Static text parts
        eq_font = {"font_size": 36}
        lbl_att = Text("Attention(Q, K, V) =", **eq_font)
        lbl_softmax = Text("softmax", **eq_font)
        paren_left = Text("(", font_size=80, weight=LIGHT) # Large parenthesis
        paren_right = Text(")", font_size=80, weight=LIGHT)
        # Fraction Components
        # Numerator: Q K^T
        # We define these as the targets for the transform
        target_q = Text("Q", color=C_QUERY, **eq_font)
        target_k = Text("K", color=C_KEY, **eq_font)
        target_t = Text("T", color=WHITE, font_size=24) # Transpose symbol
        # Layout Numerator manually to ensure tight packing
        # Q K^T
        target_k.next_to(target_q, RIGHT, buff=0.15)
        target_t.next_to(target_k.get_corner(UR), RIGHT, buff=0.05).shift(UP * 0.05)
        numerator = VGroup(target_q, target_k, target_t)
        # Denominator: sqrt(d_k)
        target_sqrt = Text("√d_k", color=WHITE, font_size=28)
        # Fraction Line
        # Width based on numerator
        div_line = Line(LEFT, RIGHT, color=WHITE).set_width(numerator.width + 0.4)
        # Assemble Fraction Group
        fraction = VGroup(numerator, div_line, target_sqrt).arrange(DOWN, buff=0.15)
        # Final Value Matrix V
        target_v = Text("V", color=C_VALUE, **eq_font)
        # Assemble Right Hand Side
        # softmax ( fraction ) V
        rhs = VGroup(lbl_softmax, paren_left, fraction, paren_right, target_v).arrange(RIGHT, buff=0.2)
        # Align V slightly better (vertically centered)
        target_v.align_to(lbl_softmax, DOWN) # Align baseline roughly
        # Full Equation Group
        equation = VGroup(lbl_att, rhs).arrange(RIGHT, buff=0.3).move_to(DOWN * 0.5)
        # 3. ANIMATION SEQUENCE (Total ~14.37s)
        # [0.0 - 1.5] Fade In Input Matrices
        self.play(FadeIn(input_matrices, shift=DOWN * 0.5), run_time=1.5)
        # [1.5 - 3.0] Show Dimensions
        self.play(Write(dims), run_time=1.5)
        # [3.0 - 5.0] Wait/Narration Sync ("...three specific matrices...")
        self.wait(2.0)
        # [5.0 - 7.0] Setup Equation Skeleton
        # Fade out dimensions, write the static math parts
        # We group the static parts
        skeleton = VGroup(lbl_att, lbl_softmax, paren_left, div_line, target_sqrt, paren_right)
        self.play(
            FadeOut(dims),
            Write(skeleton),
            run_time=2.0
        )
        # [7.0 - 8.5] Transform Q -> Equation
        self.play(
            ReplacementTransform(q_group, target_q),
            run_time=1.5
        )
        # [8.5 - 10.0] Transform K -> Equation (plus Transpose T)
        self
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 14.372
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
