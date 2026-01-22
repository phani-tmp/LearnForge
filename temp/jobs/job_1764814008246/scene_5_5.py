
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
        # 1. Setup Timeline
        # A horizontal line representing the sequence of tokens
        timeline = NumberLine(
            x_range=[-4, 4, 1],
            length=10,
            include_numbers=False,
            color=GREY
        ).shift(DOWN * 2)
        # 2. Define Positions p and p+k
        # p is the current position, p+k is the target relative position
        p_pos = timeline.n2p(-1.5)
        pk_pos = timeline.n2p(1.5)
        dot_p = Dot(point=p_pos, color=BLUE)
        lbl_p = Text("p", font_size=24, color=BLUE).next_to(dot_p, DOWN)
        dot_pk = Dot(point=pk_pos, color=GREEN)
        lbl_pk = Text("p + k", font_size=24, color=GREEN).next_to(dot_pk, DOWN)
        # Grouping for animations
        p_group = VGroup(dot_p, lbl_p)
        pk_group = VGroup(dot_pk, lbl_pk)
        # 3. Vectors representing Positional Encodings (PE)
        # Represented as arrows pointing UP from the timeline
        vec_p = Arrow(start=p_pos, end=p_pos + UP*2.5, buff=0, color=BLUE, stroke_width=5, max_tip_length_to_length_ratio=0.15)
        lbl_vec_p = Text("PE(p)", font_size=20, color=BLUE).next_to(vec_p, LEFT, buff=0.1)
        vec_pk = Arrow(start=pk_pos, end=pk_pos + UP*2.5, buff=0, color=GREEN, stroke_width=5, max_tip_length_to_length_ratio=0.15)
        lbl_vec_pk = Text("PE(p + k)", font_size=20, color=GREEN).next_to(vec_pk, RIGHT, buff=0.1)
        # 4. Offset Visualization (k)
        # A brace connecting p and p+k to show the fixed distance
        points_group = VGroup(dot_p, dot_pk)
        brace_k = Brace(points_group, DOWN, buff=0.5)
        lbl_k = Text("Fixed Offset k", font_size=20, color=YELLOW).next_to(brace_k, DOWN)
        # 5. Transformation Visualization
        # A curved arrow representing the linear function connecting the two vectors
        transform_arrow = CurvedArrow(
            start_point=vec_p.get_end(),
            end_point=vec_pk.get_end(),
            angle=-PI/2,
            color=YELLOW
        )
        lbl_transform = Text("Linear Transform", font_size=24, color=YELLOW).next_to(transform_arrow, UP)
        # 6. Equation (Text based, no Text)
        # PE(p+k) = M * PE(p)
        eq_lhs = Text("PE(p + k)", font_size=36, color=GREEN)
        eq_eq = Text(" = ", font_size=36, color=WHITE)
        eq_m = Text("Matrix M", font_size=36, color=YELLOW)
        eq_dot = Text(" • ", font_size=36, color=WHITE)
        eq_rhs = Text("PE(p)", font_size=36, color=BLUE)
        # Arrange equation at the top
        equation = VGroup(eq_lhs, eq_eq, eq_m, eq_dot, eq_rhs).arrange(RIGHT).to_edge(UP, buff=1)
        # ==================== ANIMATION SEQUENCE ====================
        # Phase 1: Context (Timeline and Positions) [0s - 3s]
        self.play(Create(timeline), run_time=1)
        self.play(
            FadeIn(p_group, shift=UP),
            FadeIn(pk_group, shift=UP),
            run_time=2
        )
        # Phase 2: The Vectors & Offset [3s - 7s]
        self.play(
            GrowArrow(vec_p), Write(lbl_vec_p),
            GrowArrow(vec_pk), Write(lbl_vec_pk),
            run_time=2
        )
        self.play(
            GrowFromCenter(brace_k), 
            FadeIn(lbl_k), 
            run_time=2
        )
        # Phase 3: The Linear Relation [7s - 10s]
        self.play(Create(transform_arrow), run_time=1.5)
        self.play(Write(lbl_transform), run_time=1.5)
        # Phase 4: The Mechanism / Equation Derivation [10s - 13s]
        # We transform the scene labels into the formal equation at the top
        # Create copies for the transform so the scene doesn't break
        c_lbl_vec_pk = lbl_vec_pk.copy()
        c_lbl_vec_p = lbl_vec_p.copy()
        c_lbl_transform = lbl_transform.copy()
        self.play(
            ReplacementTransform(c_lbl_vec_pk, eq_lhs),
            Write(eq_eq),
            ReplacementTransform(c_lbl_transform, eq_m),
            Write(eq_dot),
            ReplacementTransform(c_lbl_vec_p, eq_rhs),
            run_time=3
        )
        # Phase 5: Locking Attention (Pulse) [13s - 15.14s]
        # Visual cue that the model attends to position p+k based on this math
        attention_box = SurroundingRectangle(vec_pk, color=YELLOW, buff=0.1)
        self.play(Create(attention_box), run_time=0.5)
        self.play(FadeOut(attention_box), run_time=0.5)
        # Final wait to fill exact time
        self.wait(1.14)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 15.14
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
