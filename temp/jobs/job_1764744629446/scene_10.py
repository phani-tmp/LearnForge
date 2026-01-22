
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("SLO 10: The Encoder Layer Stru", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # --- SETTINGS & OBJECT CREATION ---
        # Colors based on 3b1b / Transformer paper aesthetics
        C_ATT = BLUE_C
        C_FFN = TEAL_C
        C_NORM = YELLOW_D
        C_IN = WHITE
        C_RES = GREY_B
        # Geometry Constants
        BOX_W = 5.0
        ATT_H = 1.2
        FFN_H = 1.2
        NORM_H = 0.6
        BUFF_S = 0.2  # Small buffer
        BUFF_L = 0.6  # Large buffer
        # 1. Create Structure Blocks (Bottom to Top)
        # Multi-Head Attention Block
        att_rect = Rectangle(width=BOX_W, height=ATT_H, color=C_ATT, fill_opacity=0.2)
        att_text = Text("Multi-Head Attention", font_size=24).move_to(att_rect)
        att_group = VGroup(att_rect, att_text)
        # Add & Norm 1
        norm1_rect = Rectangle(width=BOX_W, height=NORM_H, color=C_NORM, fill_opacity=0.2)
        norm1_text = Text("Add & Norm", font_size=18).move_to(norm1_rect)
        norm1_group = VGroup(norm1_rect, norm1_text)
        # Feed Forward Block
        ffn_rect = Rectangle(width=BOX_W, height=FFN_H, color=C_FFN, fill_opacity=0.2)
        ffn_text = Text("Feed Forward", font_size=24).move_to(ffn_rect)
        ffn_group = VGroup(ffn_rect, ffn_text)
        # Add & Norm 2
        norm2_rect = Rectangle(width=BOX_W, height=NORM_H, color=C_NORM, fill_opacity=0.2)
        norm2_text = Text("Add & Norm", font_size=18).move_to(norm2_rect)
        norm2_group = VGroup(norm2_rect, norm2_text)
        # Positioning the stack
        norm2_group.move_to(UP * 2.2)
        ffn_group.next_to(norm2_group, DOWN, buff=BUFF_S)
        norm1_group.next_to(ffn_group, DOWN, buff=BUFF_L)
        att_group.next_to(norm1_group, DOWN, buff=BUFF_S)
        structure = VGroup(att_group, norm1_group, ffn_group, norm2_group)
        structure.move_to(ORIGIN) # Center the whole stack
        # Surrounding Frame (Encoder Layer Boundary)
        frame = DashedVMobject(
            Rectangle(width=BOX_W + 2.5, height=structure.height + 1.0, color=GREY),
            num_dashes=40
        )
        frame.move_to(structure.get_center())
        label_encoder = Text("Encoder Layer", font_size=28, color=GREY_A)
        label_encoder.rotate(PI/2).next_to(frame, RIGHT, buff=0.2)
        # Input Data (Vectors represented as circles)
        start_pos = att_group.get_bottom() + DOWN * 1.2
        dots = VGroup(*[Circle(radius=0.12, color=C_IN, fill_opacity=1) for _ in range(3)])
        dots.arrange(RIGHT, buff=0.5)
        dots.move_to(start_pos)
        label_inputs = Text("Inputs", font_size=20).next_to(dots, DOWN, buff=0.2)
        # --- ANIMATION SEQUENCE ---
        # 1. Intro: Reveal Structure (Approx 2s)
        self.play(
            FadeIn(structure, shift=UP),
            Create(frame),
            Write(label_encoder),
            run_time=1.5
        )
        self.play(
            FadeIn(dots, shift=UP), 
            Write(label_inputs), 
            run_time=0.5
        )
        # 2. Sub-layer 1: Attention + Residual (Approx 4s)
        # Move inputs to split point
        split_point_1 = att_group.get_bottom() + DOWN * 0.15
        self.play(
            dots.animate.move_to(split_point_1), 
            FadeOut(label_inputs), 
            run_time=0.8
        )
        
        # Dynamic Duration Hold
        # We wait for the specific audio duration passed by the engine
        self.wait(11.296)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
