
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
        # Scene 1: Vector Representation and Basic Arithmetic - Part 5
        # Narration: "Finally, we have scalar multiplication. This involves taking a single number, or scalar, and multiplying it by every individual element inside the vector list."
        # 1. Setup Objects
        scalar_val = 3
        vector_vals = [2, 1, 4]
        result_vals = [s * scalar_val for s in vector_vals]
        # Define text styles
        font_s = 48
        color_scalar = YELLOW
        color_vec = BLUE
        color_res = GREEN
        # Create the Scalar
        scalar_text = Text(str(scalar_val), font_size=60, color=color_scalar)
        scalar_text.move_to(LEFT * 3)
        # Create the Vector Elements (Initial)
        v_elems = VGroup()
        for val in vector_vals:
            v_elems.add(Text(str(val), font_size=font_s, color=color_vec))
        v_elems.arrange(DOWN, buff=0.8)
        v_elems.move_to(RIGHT * 2)
        # Create Vector Brackets
        # We use simple Text for brackets to avoid LaTeX, scaled up
        bracket_l = Text("[", font_size=120, weight="LIGHT")
        bracket_r = Text("]", font_size=120, weight="LIGHT")
        bracket_l.next_to(v_elems, LEFT, buff=0.2)
        bracket_r.next_to(v_elems, RIGHT, buff=0.2)
        brackets = VGroup(bracket_l, bracket_r)
        # Group for the vector
        vector_group = VGroup(brackets, v_elems)
        # 2. Intro Animation (0s - 3s)
        # "Finally, we have scalar multiplication."
        self.play(
            FadeIn(scalar_text, shift=UP),
            FadeIn(vector_group, shift=UP),
            run_time=2
        )
        self.wait(1)
        # 3. Distribution Animation (3s - 7s)
        # "This involves taking a single number..."
        # Highlight scalar
        self.play(scalar_text.animate.scale(1.2), run_time=0.5)
        self.play(scalar_text.animate.scale(1/1.2), run_time=0.5)
        # "...and multiplying it by every individual element..."
        # Create copies of the scalar to distribute
        scalar_copies = VGroup()
        mult_signs = VGroup()
        calc_group = VGroup() # To hold the "3 x 2" layout
        for i, elem in enumerate(v_elems):
            # Create copy of scalar
            s_copy = Text(str(scalar_val), font_size=font_s, color=color_scalar)
            s_copy.move_to(scalar_text.get_center())
            scalar_copies.add(s_copy)
            # Create multiplication sign
            m_sign = Text("×", font_size=40, color=WHITE)
            mult_signs.add(m_sign)
        # Animate scalar copies moving to the vector
        # We need to determine where they go. We want to form "3 x 2" inside the brackets.
        # This requires moving the brackets out.
        # Calculate new positions for the "expanded" state
        expanded_center = v_elems.get_center()
        # We want: [ 3 x 2 ]
        #          [ 3 x 1 ]
        #          [ 3 x 4 ]
        # Create a temporary layout to get positions
        temp_rows = VGroup()
        for i, val in enumerate(vector_vals):
            row = VGroup(
                Text(str(scalar_val), font_size=font_s),
                Text("×", font_size=40),
                Text(str(val), font_size=font_s)
            ).arrange(RIGHT, buff=0.2)
            temp_rows.add(row)
        temp_rows.arrange(DOWN, buff=0.8).move_to(v_elems.get_center())
        # Animate brackets widening
        self.play(
            bracket_l.animate.move_to(temp_rows.get_left() + LEFT * 0.4),
            bracket_r.animate.move_to(temp_rows.get_right() + RIGHT * 0.4),
            run_time=1.0
        )
        # Animate copies and mult signs moving in
        anims = []
        for i in range(3):
            # Target positions based on the temp_rows layout
            target_s = temp_rows[i][0].get_center()
            target_m = temp_rows[i][1].get_center()
            target_v = temp_rows[i][2].get_center() # Where the existing number should go
            # Move scalar copy
            anims.append(Transform(scalar_copies[i], temp_rows[i][0].set_color(color_scalar)))
            # Fade in mult sign at target
            mult_signs[i].move_to(target_m)
            anims.append(FadeIn(mult_signs[i]))
            # Shift existing vector element slightly to the right
            anims.append(v_elems[i].animate.move_to(target_v))
        self.play(*anims, run_time=1.5)
        self.wait(0.5)
        # 4. Calculation Animation (7s - 10.5s)
        # Transform "3 x 2" -> "6"
        final_res_group = VGroup()
        for i, res in enumerate(result_vals):
            r_text = Text(str(res), font_size=font_s, color=color_res)
            final_res_group.add(r_text)
        final_res_group.arrange(DOWN, buff=0.8).move_to(vector_group.get_center())
        # Prepare cleanup transform
        transform_anims = []
        # Move brackets back in
        transform_anims.append(bracket_l.animate.next_to(final_res_group, LEFT, buff=0.3))
        transform_anims.append(bracket_r.animate.next_to(final_res_group, RIGHT, buff=0.3))
        # Transform rows into results
        for i in range(3):
            # Group the row: scalar copy, mult sign, original vector element
            row_group = VGroup(scalar_copies[i], mult_signs[i], v_elems[i])
            transform_anims.append(ReplacementTransform(row_group, final_res_group[i]))
        self.play(*transform_anims, run_time=1.5)
        # Final highlight
        self.play(final_res_group.animate.scale(1.1), run_time=0.5)
        self.play(final_res_group.animate.scale(1/1.1), run_time=0.5)
        self.wait(1.032)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 10.532
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
