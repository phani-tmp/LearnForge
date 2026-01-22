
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
        # --- styles ---
        c_color = BLUE
        w_color = TEAL
        k_color = GREEN
        merged_color = YELLOW
        text_color = WHITE
        # --- Visual Elements Setup ---
        # 1. Initial Simple Equation: Score = q^T * k
        lbl_score = Text("Score =", font_size=40, color=text_color)
        lbl_q = MarkupText("q<sup>T</sup>", font_size=40, color=c_color)
        lbl_dot_simple = Text("·", font_size=40, color=text_color)
        lbl_k = Text("k", font_size=40, color=k_color)
        simple_eq_group = VGroup(lbl_score, lbl_q, lbl_dot_simple, lbl_k).arrange(RIGHT, buff=0.2)
        simple_eq_group.move_to(ORIGIN)
        # 2. Expanded Equation Components
        # Layout: Score = c_Q · W_UQ · W_UK · c_KV
        # Common box size
        box_w, box_h = 1.2, 1.2
        # c_Q Block
        cq_rect = Rectangle(width=box_w, height=box_h, color=c_color, fill_opacity=0.3)
        cq_text = MarkupText("c<sub>Q</sub>", font_size=24)
        cq_grp = VGroup(cq_rect, cq_text)
        # W_UQ Block
        wuq_rect = Rectangle(width=box_w, height=box_h, color=w_color, fill_opacity=0.3)
        wuq_text = MarkupText("W<sub>UQ</sub>", font_size=24)
        wuq_grp = VGroup(wuq_rect, wuq_text)
        # W_UK Block
        wuk_rect = Rectangle(width=box_w, height=box_h, color=w_color, fill_opacity=0.3)
        wuk_text = MarkupText("W<sub>UK</sub>", font_size=24)
        wuk_grp = VGroup(wuk_rect, wuk_text)
        # c_KV Block
        ckv_rect = Rectangle(width=box_w, height=box_h, color=k_color, fill_opacity=0.3)
        ckv_text = MarkupText("c<sub>KV</sub>", font_size=24)
        ckv_grp = VGroup(ckv_rect, ckv_text)
        # Dots
        dot1 = Text("·", font_size=40)
        dot2 = Text("·", font_size=40)
        dot3 = Text("·", font_size=40)
        # Grouping for expansion target
        # q^T becomes c_Q . W_UQ
        q_expanded = VGroup(cq_grp, dot1, wuq_grp).arrange(RIGHT, buff=0.15)
        # k becomes W_UK . c_KV
        k_expanded = VGroup(wuk_grp, dot3, ckv_grp).arrange(RIGHT, buff=0.15)
        # Full expanded equation
        # Score = [c_Q . W_UQ] . [W_UK . c_KV]
        expanded_eq_group = VGroup(
            lbl_score.copy(),
            q_expanded,
            dot2,
            k_expanded
        ).arrange(RIGHT, buff=0.2).move_to(ORIGIN)
        # 3. Merged State Components
        merged_rect = Rectangle(width=box_w*1.8, height=box_h*1.5, color=merged_color, fill_opacity=0.5)
        merged_text = Text("W_absorbed", font_size=24, color=BLACK)
        merged_grp = VGroup(merged_rect, merged_text)
        # Dots for final state
        f_dot1 = Text("·", font_size=40)
        f_dot2 = Text("·", font_size=40)
        # Final Layout: Score = c_Q . W_absorbed . c_KV
        final_eq_group = VGroup(
            lbl_score.copy(),
            cq_grp.copy(),
            f_dot1,
            merged_grp,
            f_dot2,
            ckv_grp.copy()
        ).arrange(RIGHT, buff=0.3).move_to(ORIGIN)
        # --- Animations ---
        # 1. Show simple equation (0s - 2s)
        self.play(Write(simple_eq_group), run_time=1.5)
        self.wait(0.5)
        # 2. Expand to full matrix form (2s - 5s)
        # Narration: "The up-projection matrices for Queries and Keys..."
        self.play(
            ReplacementTransform(simple_eq_group[0], expanded_eq_group[0]), # Score =
            ReplacementTransform(lbl_q, q_expanded),                        # q -> c W
            ReplacementTransform(lbl_dot_simple, dot2),                     # .
            ReplacementTransform(lbl_k, k_expanded),                        # k -> W c
            run_time=2.5
        )
        self.wait(0.5)
        # 3. Highlight W matrices (5s - 7s)
        # Identify the matrices to merge
        matrices_to_merge = VGroup(wuq_grp, dot2, wuk_grp)
        highlight_rect = SurroundingRectangle(matrices_to_merge, color=YELLOW, buff=0.15)
        self.play(Create(highlight_rect), run_time=1.5)
        # 4. Merge Animation (7s - 11s)
        # Narration: "...are mathematically merged into the attention score calculation."
        # We transform the middle section into the merged block
        # And shift the outer parts (c_Q and c_KV) to connect
        # Prepare the target positions based on final_eq_group
        # We need to be careful with VGroups in transforms.
        self.play(
            ReplacementTransform(VGroup(wuq_grp, wuk_grp, dot2, highlight_rect), merged_grp),
            ReplacementTransform(dot1, f_dot1),
            ReplacementTransform(dot3, f_dot2),
            # Move the outer vectors to their new positions in final_eq_group
            ReplacementTransform(cq_grp, final_eq_group[1]),
            ReplacementTransform(ckv_grp, final_eq_group[5]),
            # Ensure Score label stays aligned
            ReplacementTransform(expanded_eq_group[0], final_eq_group[0]),
            run_time=3.5
        )
        # 5. Direct Connection Visualization (11s - 13s)
        #
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 13.076
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
