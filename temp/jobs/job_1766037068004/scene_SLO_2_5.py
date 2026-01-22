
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
        # ---------------------------------------------------------
        # 1. SETUP & INTRO
        # ---------------------------------------------------------
        # Title text
        title = Text("Absorbed Matrix Multiplications", font_size=40, color=WHITE)
        title.to_edge(UP)
        self.add(title)
        # Define styles
        matrix_color_k = GREEN
        matrix_color_v = TEAL
        matrix_color_q = BLUE
        glow_color = YELLOW
        # Helper to create matrix visuals
        def create_matrix_pane(label_markup, color, pos):
            # Outer rectangle
            rect = Rectangle(height=1.8, width=1.4, color=color, fill_opacity=0.3, fill_color=color)
            # Label with subscript using MarkupText
            lbl = MarkupText(label_markup, font_size=24, color=WHITE)
            # Group them
            return VGroup(rect, lbl).move_to(pos)
        # Create Up-Projection Matrices (Left Side)
        w_uk = create_matrix_pane("W<sub>UK</sub>", matrix_color_k, LEFT * 4 + UP * 1.2)
        w_uv = create_matrix_pane("W<sub>UV</sub>", matrix_color_v, LEFT * 4 + DOWN * 1.2)
        # Create Query Computation Block (Right Side)
        # A large container representing the attention mechanism
        attn_frame = Rectangle(height=5.5, width=4.5, color=BLUE_E, fill_opacity=0.1, stroke_width=2)
        attn_label = Text("Attention Core", font_size=20, color=BLUE_A).next_to(attn_frame, UP, buff=0.1)
        # Inside the block: The Query Projection Matrix W_UQ
        w_uq = create_matrix_pane("W<sub>UQ</sub>", matrix_color_q, RIGHT * 2 + UP * 1.2)
        # Placeholder for Value processing inside the block (to receive W_UV)
        v_proc_placeholder = Rectangle(height=1.8, width=1.4, color=GREY, stroke_opacity=0.5).move_to(RIGHT * 2 + DOWN * 1.2)
        v_proc_label = Text("Values", font_size=20, color=GREY).move_to(v_proc_placeholder)
        v_proc = VGroup(v_proc_placeholder, v_proc_label)
        # Group the main block elements
        query_block = VGroup(attn_frame, attn_label, w_uq, v_proc)
        # Animation: Fade in components
        self.play(
            FadeIn(w_uk, shift=RIGHT),
            FadeIn(w_uv, shift=RIGHT),
            FadeIn(query_block, shift=LEFT),
            run_time=2.0
        )
        self.wait(0.5)
        # ---------------------------------------------------------
        # 2. GLOW & HIGHLIGHT
        # ---------------------------------------------------------
        # Narration: "Finally, we optimize the computation..."
        # Matrices glow to indicate they are active
        self.play(
            w_uk.animate.set_stroke(glow_color, width=6).set_style(fill_opacity=0.6),
            w_uv.animate.set_stroke(glow_color, width=6).set_style(fill_opacity=0.6),
            w_uq.animate.set_stroke(glow_color, width=6), # W_UQ also glows as per visual plan
            run_time=1.5
        )
        # ---------------------------------------------------------
        # 3. ABSORPTION ANIMATION
        # ---------------------------------------------------------
        # Narration: "...merged directly into the attention calculation..."
        # Define the fused result for the Query side
        fused_label_text = "W<sub>UQ</sub> · W<sub>UK</sub><sup>T</sup>"
        fused_q_rect = Rectangle(height=1.8, width=2.8, color=PURPLE, fill_opacity=0.5, fill_color=PURPLE)
        fused_q_lbl = MarkupText(fused_label_text, font_size=24, color=YELLOW)
        fused_matrix_q = VGroup(fused_q_rect, fused_q_lbl).move_to(w_uq.get_center())
        # Define the fused result for the Value side
        fused_v_rect = Rectangle(height=1.8, width=2.8, color=PURPLE, fill_opacity=0.5, fill_color=PURPLE)
        fused_v_lbl = Text("Fused Values", font_size=20, color=WHITE)
        fused_matrix_v = VGroup(fused_v_rect, fused_v_lbl).move_to(v_proc.get_center())
        # Animate the matrices sliding into the block
        # They move from left to right, overlapping their targets
        self.play(
            w_uk.animate.move_to(w_uq.get_center()),
            w_uv.animate.move_to(v_proc.get_center()),
            run_time=2.5,
            rate_func=rush_into
        )
        # ---------------------------------------------------------
        # 4. FUSION FLASH
        # ---------------------------------------------------------
        # Create flash effects at impact points
        flash_q = Circle(radius=1.0, color=WHITE, stroke_width=4).move_to(w_uq.get_center())
        flash_v = Circle(radius=1.0, color=WHITE, stroke_width=4).move_to(v_proc.get_center())
        # Transform inputs + targets into fused versions
        # Note: We group the source objects for ReplacementTransform to avoid unpacking errors
        source_group_q = VGroup(w_uq, w_uk)
        source_group_v = VGroup(v_proc, w_uv)
        self.play(
            ReplacementTransform(source_group_q, fused_matrix_q),
            ReplacementTransform(source_group_v, fused_matrix_v),
            Create(flash_q),
            Create(flash_v),
            run_time=0.4
        )
        # Fade out flashes and stabilize
        self.play(
            FadeOut(flash_q),
            FadeOut(flash_v),
            fused_matrix_q.animate.set_stroke(YELLOW, width=2),
            fused_matrix_v.animate.set_stroke(YELLOW, width=2),
            run_time=1.0
        )
        # ---------------------------------------------------------
        # 5. CONCLUSION
        # ---------------------------------------------------------
        # Narration: "...reducing FLOPs without expanding the data back unnecessarily."
        # Add a label showing the benefit
        benefit_text = Text("FLOPs Reduced", font_size=28, color=GREEN)
        benefit_text.next_to(fused_matrix_v, DOWN, buff=0.4)
        # Draw an arrow indicating the optimization
        arrow = Arrow(start=benefit_text.get_top(), end=fused_matrix_v.get_bottom(), color=GREEN, buff=0.1)
        self.play(
            Write(benefit_text),
            Create(arrow),
            run_time=1.5
        )
        # Final emphasis on the fused query matrix
        self.play(
            Indicate(fused_matrix_q, color=YELLOW, scale_factor=1.1),
            run_time=2.0
        )
        # Hold for scene transition
        self.wait(3.8)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 15.212
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
