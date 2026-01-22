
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
        # Scene 2: DeepSeek-V3 MLA: Low-Rank Joint Compression (c_KV) Mechanism - Part 7
        # Focus: Absorbed Matrix Multiplication (Merging W_UK into Query)
        # 1. Setup Objects
        # Query Vector (q)
        q_vec = Rectangle(height=3.0, width=0.6, color=BLUE, fill_opacity=0.6)
        q_vec.move_to(LEFT * 4)
        q_label = Text("q", font_size=36, color=BLUE).next_to(q_vec, UP)
        q_group = VGroup(q_vec, q_label)
        # Up-Projection Matrix (W_UK)
        # Represented as a grid/matrix
        w_uk = VGroup(*[
            Rectangle(height=3.0, width=2.5, color=YELLOW, fill_opacity=0.4),
            Line(start=UP*1.5, end=DOWN*1.5, color=YELLOW).move_to(LEFT*0.8),
            Line(start=UP*1.5, end=DOWN*1.5, color=YELLOW).move_to(RIGHT*0.8),
            Line(start=LEFT*1.25, end=RIGHT*1.25, color=YELLOW).move_to(UP*0.5),
            Line(start=LEFT*1.25, end=RIGHT*1.25, color=YELLOW).move_to(DOWN*0.5),
        ])
        w_uk.move_to(ORIGIN) # Center initially
        w_label = MarkupText("W<sub>UK</sub>", font_size=36, color=YELLOW).next_to(w_uk, UP)
        w_group = VGroup(w_uk, w_label)
        # Compressed KV (c_KV)
        # Smaller vector
        c_kv = Rectangle(height=1.5, width=0.6, color=GREEN, fill_opacity=0.6)
        c_kv.move_to(RIGHT * 4)
        c_label = MarkupText("c<sub>KV</sub>", font_size=36, color=GREEN).next_to(c_kv, UP)
        c_group = VGroup(c_kv, c_label)
        # 2. Equation Construction (Using Text/MarkupText, NO LaTeX)
        # Initial: q^T ( W_UK c_KV )
        eq_q = MarkupText("q<sup>T</sup>", font_size=40, color=BLUE)
        eq_lp = Text("(", font_size=40, color=WHITE)
        eq_w = MarkupText("W<sub>UK</sub>", font_size=40, color=YELLOW)
        eq_c = MarkupText("c<sub>KV</sub>", font_size=40, color=GREEN)
        eq_rp = Text(")", font_size=40, color=WHITE)
        initial_eq = VGroup(eq_q, eq_lp, eq_w, eq_c, eq_rp).arrange(RIGHT, buff=0.2)
        initial_eq.to_edge(DOWN, buff=1.0)
        # 3. Animation Sequence
        # Phase 1: Intro (0s - 4s)
        self.play(
            FadeIn(q_group, shift=DOWN),
            FadeIn(w_group, shift=DOWN),
            FadeIn(c_group, shift=DOWN),
            run_time=2.0
        )
        # Show standard calculation flow (arrows)
        arrow_1 = Arrow(start=c_kv.get_left(), end=w_uk.get_right(), color=WHITE, buff=0.1)
        arrow_2 = Arrow(start=w_uk.get_left(), end=q_vec.get_right(), color=WHITE, buff=0.1)
        self.play(Create(arrow_1), run_time=1.0)
        self.play(Create(arrow_2), Write(initial_eq), run_time=1.0)
        self.wait(0.5)
        # Phase 2: Highlighting the Inefficiency (4s - 8s)
        # Highlight (W_UK c_KV) part - materializing the key
        highlight_box = SurroundingRectangle(VGroup(eq_w, eq_c), color=RED, buff=0.1)
        self.play(Create(highlight_box), run_time=1.0)
        inefficiency_text = Text("Materializing Expanded Keys", font_size=24, color=RED)
        inefficiency_text.next_to(highlight_box, UP)
        self.play(Write(inefficiency_text), run_time=1.0)
        self.wait(2.0)
        # Phase 3: The Optimization - Absorbed Matrix Mul (8s - 13s)
        # Remove arrows and highlight
        self.play(
            FadeOut(arrow_1), 
            FadeOut(arrow_2), 
            FadeOut(highlight_box), 
            FadeOut(inefficiency_text),
            run_time=1.0
        )
        # Animate W_UK moving towards q
        self.play(
            w_group.animate.move_to(q_vec.get_center()),
            run_time=2.0
        )
        # Merge effect
        absorbed_q = Rectangle(height=3.0, width=0.6, color=TEAL, fill_opacity=0.8).move_to(q_vec.get_center())
        absorbed_label = MarkupText("q<sup>T</sup>W<sub>UK</sub>", font_size=30, color=TEAL).next_to(absorbed_q, UP)
        absorbed_group = VGroup(absorbed_q, absorbed_label)
        flash = Circle(color=WHITE, radius=1.0).move_to(q_vec.get_center())
        self.play(
            ReplacementTransform(VGroup(q_group, w_group), absorbed_group),
            FadeOut(flash, scale=1.5),
            run_time=1.0
        )
        self.wait(1.0)
        # Phase 4: Equation Morph (13s - 16s)
        # Target: ( q^T W_UK ) c_KV
        # We need to rearrange the VGroup parts
        # Current order in initial_eq: q, (, w, c, )
        # Target order: (, q, w, ), c
        new_lp = Text("(", font_size=40, color=WHITE)
        new_rp = Text(")", font_size=40, color=WHITE)
        # Define target positions manually relative to center
        target_group = VGroup(
            new_lp, 
            eq_q.copy(), 
            eq_w.copy(), 
            new_rp, 
            eq_c.copy()
        ).arrange(RIGHT, buff=0.2).move_to(initial_eq.get_center())
        # Transform equation
        self.play(
            Transform(initial_eq[1], target_group[0]), # ( moves to start
            Transform(initial_eq[0], target_group[1]), # q stays relative
            Transform(initial_eq[2], target_group[2]), # W stays relative
            Transform(initial_eq[4], target_group[3]), # ) moves to middle
            Transform(initial_eq[3], target_group[4]), # c moves to end
            run_time=2.0
        )
        # Color the merged term in equation to match visual
        merged_term_rect = SurroundingRectangle(VGroup(initial_eq[0], initial_eq[1], initial_eq[2], initial_eq[4]), color=TEAL, buff=0.1)
        # Note: indices of initial_eq are now transformed visually but object references remain. 
        # Visual order is now: (, q, w, ), c. 
        # The indices in the VGroup initial_eq haven't changed order in the list, just positions.
        # initial_eq[1] is now first visually '(', initial_eq[0] is second 'q', etc.
        self.play(Create(merged_term_rect), run_time=1.0)
        # Phase 5: Direct Connection (16s - 19s)
        # Draw line from Absorbed Query directly to c_KV
        direct_arrow = Arrow(start=absorbed_q.get_right(), end=c_kv.get_left(), color=TEAL, buff=0.1)
        final_label = Text("Direct Computation", font_size=24, color=TEAL).next_to(direct_arrow, UP)
        self.play(
            GrowArrow(direct_arrow),
            Write(final_label),
            run_time=1.5
        )
        self.wait(1.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 18.692
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
