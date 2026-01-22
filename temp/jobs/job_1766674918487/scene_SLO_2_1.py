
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
        # ---------------------------------------------------------
        # SETUP & CONFIGURATION
        # ---------------------------------------------------------
        # Vectors: A = [2, 3], B = [4, 1]
        vec_a_coords = np.array([2, 3, 0])
        vec_b_coords = np.array([4, 1, 0])
        # Colors
        col_a = BLUE
        col_b = YELLOW
        col_proj = RED
        # Shift scene slightly to left to make room for calculation on right
        scene_shift = LEFT * 2
        # ---------------------------------------------------------
        # PHASE 1: VECTOR INTRODUCTION
        # Narration: "A less obvious but crucial tool is the dot product."
        # ---------------------------------------------------------
        # Create Plane (faded)
        plane = NumberPlane(
            x_range=[-1, 6, 1],
            y_range=[-1, 5, 1],
            background_line_style={"stroke_opacity": 0.3}
        ).move_to(scene_shift)
        # Create Vectors
        arrow_a = Arrow(plane.get_origin(), plane.c2p(*vec_a_coords), buff=0, color=col_a)
        arrow_b = Arrow(plane.get_origin(), plane.c2p(*vec_b_coords), buff=0, color=col_b)
        label_a = Text("A", color=col_a, font_size=24).next_to(arrow_a.get_end(), UP)
        label_b = Text("B", color=col_b, font_size=24).next_to(arrow_b.get_end(), DR, buff=0.1)
        group_vectors = VGroup(arrow_a, arrow_b, label_a, label_b)
        self.play(FadeIn(plane), run_time=1)
        self.play(GrowArrow(arrow_a), GrowArrow(arrow_b), Write(label_a), Write(label_b), run_time=1.5)
        # ---------------------------------------------------------
        # PHASE 2: COMPONENT MULTIPLICATION
        # Narration: "This is calculated by multiplying corresponding elements..."
        # ---------------------------------------------------------
        # Create Column Vector representations on the right side
        # Vector A Text
        txt_a_bracket_l = Text("[", font_size=48, color=col_a)
        txt_a_x = Text("2", font_size=36, color=col_a)
        txt_a_y = Text("3", font_size=36, color=col_a)
        txt_a_bracket_r = Text("]", font_size=48, color=col_a)
        # Group internal numbers
        nums_a = VGroup(txt_a_x, txt_a_y).arrange(DOWN, buff=0.3)
        vec_a_text = VGroup(txt_a_bracket_l, nums_a, txt_a_bracket_r).arrange(RIGHT, buff=0.1)
        vec_a_text.to_edge(UR).shift(DOWN * 0.5 + LEFT * 0.5)
        # Vector B Text (positioned next to A)
        txt_b_bracket_l = Text("[", font_size=48, color=col_b)
        txt_b_x = Text("4", font_size=36, color=col_b)
        txt_b_y = Text("1", font_size=36, color=col_b)
        txt_b_bracket_r = Text("]", font_size=48, color=col_b)
        nums_b = VGroup(txt_b_x, txt_b_y).arrange(DOWN, buff=0.3)
        vec_b_text = VGroup(txt_b_bracket_l, nums_b, txt_b_bracket_r).arrange(RIGHT, buff=0.1)
        vec_b_text.next_to(vec_a_text, RIGHT, buff=0.5)
        # Dot symbol between vectors
        dot_sym = Text("·", font_size=48).move_to((vec_a_text.get_center() + vec_b_text.get_center()) / 2)
        self.play(
            FadeIn(vec_a_text),
            FadeIn(vec_b_text),
            FadeIn(dot_sym),
            run_time=1
        )
        # Animate extraction of components
        # x-components
        copy_ax = txt_a_x.copy()
        copy_bx = txt_b_x.copy()
        # y-components
        copy_ay = txt_a_y.copy()
        copy_by = txt_b_y.copy()
        # Target positions for calculation below the vectors
        calc_start = vec_a_text.get_bottom() + DOWN * 1.5 + RIGHT * 0.5
        # Form: (2 · 4)
        group_x_calc = VGroup(
            Text("(", font_size=36),
            copy_ax,
            Text("·", font_size=36),
            copy_bx,
            Text(")", font_size=36)
        ).arrange(RIGHT, buff=0.1).move_to(calc_start + LEFT * 1.5)
        # Form: (3 · 1)
        group_y_calc = VGroup(
            Text("(", font_size=36),
            copy_ay,
            Text("·", font_size=36),
            copy_by,
            Text(")", font_size=36)
        ).arrange(RIGHT, buff=0.1).move_to(calc_start + RIGHT * 1.5)
        plus_sign = Text("+", font_size=36).move_to(calc_start)
        # Animate components moving to equation
        self.play(
            TransformFromCopy(txt_a_x, copy_ax),
            TransformFromCopy(txt_b_x, copy_bx),
            TransformFromCopy(txt_a_y, copy_ay),
            TransformFromCopy(txt_b_y, copy_by),
            FadeIn(group_x_calc[0]), FadeIn(group_x_calc[2]), FadeIn(group_x_calc[4]), # Parentheses and dots
            FadeIn(group_y_calc[0]), FadeIn(group_y_calc[2]), FadeIn(group_y_calc[4]),
            FadeIn(plus_sign),
            run_time=2
        )
        # ---------------------------------------------------------
        # PHASE 3: SUMMATION
        # Narration: "...and summing the results."
        # ---------------------------------------------------------
        # 2*4 = 8
        result_x = Text("8", font_size=36, color=GREEN).move_to(group_x_calc.get_center())
        # 3*1 = 3
        result_y = Text("3", font_size=36, color=GREEN).move_to(group_y_calc.get_center())
        self.play(
            ReplacementTransform(group_x_calc, result_x),
            ReplacementTransform(group_y_calc, result_y),
            run_time=1
        )
        # 8 + 3 = 11
        final_sum = Text("11", font_size=48, color=GREEN).move_to(plus_sign.get_center())
        self.play(
            ReplacementTransform(VGroup(result_x, plus_sign, result_y), final_sum),
            run_time=1
        )
        # Label the result
        dot_prod_label = Text("Dot Product", font_size=24).next_to(final_sum, DOWN)
        self.play(Write(dot_prod_label), run_time=0.5)
        # ---------------------------------------------------------
        # PHASE 4: GEOMETRIC PROJECTION
        # Narration: "It measures how far one vector extends in the direction of the other."
        # ---------------------------------------------------------
        # Calculate projection point mathematically
        # Proj_B(A) = (A . B) / |B|^2 * B
        dot_val = np.dot(vec_a_coords, vec_b_coords) # 11
        mag_b_sq = np.dot(vec_b_coords, vec_b_coords) # 17
        proj_factor = dot_val / mag_b_sq
        proj_point = proj_factor * vec_b_coords
        # Define visual elements for projection
        # Dashed line from Tip of A to Projection Point on B
        proj_line = DashedLine(
            start=plane.c2p(*vec_a_coords),
            end=plane.c2p(*proj_point),
            color=GREY,
            stroke_width=2
        )
        # The "Shadow" vector (Projection)
        shadow_vector = Line(
            start=plane.get_origin(),
            end=plane.c2p(*proj_point),
            color=col_proj,
            stroke_width=6
        )
        shadow_label = Text("Projection", color=col_proj, font_size=20).next_to(shadow_vector.get_center(), DOWN, buff=0.1).rotate(-0.2) # Slight rotation to match B roughly
        self.play(Create(proj_line), run_time=1)
        self.play(Create(shadow_vector), Write(shadow_label), run_time=1.5)
        # Emphasize the relationship
        self.play(
            Indicate(shadow_vector, color=WHITE),
            Indicate(final_sum, color=WHITE),
            run_time=1.5
        )
        self.wait(1)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 13.82
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
