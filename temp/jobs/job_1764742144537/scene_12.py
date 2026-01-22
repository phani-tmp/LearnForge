
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("SLO 12: Stabilizing Training: ", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # 1. Setup Architecture Elements
        # Input vector representation
        input_rect = Square(side_length=0.6, color=BLUE, fill_opacity=0.6)
        input_label = Text("x", font_size=24).move_to(input_rect)
        input_group = VGroup(input_rect, input_label).move_to(DOWN * 2.5)
        # Sub-layer block (e.g., Attention or Feed Forward)
        sublayer = Rectangle(width=4, height=1.5, color=TEAL, fill_opacity=0.2)
        sublayer_label = Text("Sub-layer", font_size=32, color=TEAL).move_to(sublayer)
        # Addition point
        plus_sign = Text("+", font_size=48).move_to(UP * 1.2)
        # Layer Norm block
        norm_layer = Rectangle(width=4, height=1, color=GREEN, fill_opacity=0.2).move_to(UP * 2.5)
        norm_label = Text("Layer Norm", font_size=28, color=GREEN).move_to(norm_layer)
        # Residual Path visualization (Line)
        # Path goes from below sublayer, around left, to plus sign
        p1 = DOWN * 1.0
        p2 = DOWN * 1.0 + LEFT * 2.5
        p3 = UP * 1.2 + LEFT * 2.5
        p4 = UP * 1.2
        residual_path_line = VMobject(color=BLUE_E, stroke_width=2)
        residual_path_line.set_points_as_corners([p1, p2, p3, p4])
        # Show initial layout
        self.play(
            FadeIn(input_group),
            Create(sublayer),
            Write(sublayer_label),
            FadeIn(plus_sign),
            Create(norm_layer),
            Write(norm_label),
            Create(residual_path_line),
            run_time=1.5
        )
        # 2. Forward Pass & Split
        # Move input to split point
        self.play(input_group.animate.move_to(DOWN * 1.0), run_time=0.5)
        # Create copies for the split
        main_path_vec = input_group.copy()
        residual_vec = input_group.copy()
        # Animate Split: One goes in, one goes around
        self.play(
            main_path_vec.animate.move_to(sublayer.get_center()),
            MoveAlongPath(residual_vec, residual_path_line),
            run_time=1.5
        )
        # 3. Transformation inside Sub-layer
        # Change main vector to represent processing F(x)
        processed_rect = Square(side_length=0.6, color=YELLOW, fill_opacity=0.6).move_to(sublayer.get_center())
        processed_label = Text("F(x)", font_size=20, color=BLACK).move_to(processed_rect)
        processed_group = VGroup(processed_rect, processed_label)
        self.play(
            ReplacementTransform(main_path_vec, processed_group),
            run_time=0.5
        )
        # 4. Addition (Residual Connection)
        # Both vectors move to the plus sign
        self.play(
            processed_group.animate.move_to(plus_sign.get_center() + RIGHT*0.5),
            residual_vec.animate.move_to(plus_sign.get_center() + LEFT*0.5),
            run_time=0.8
        )
        # Merge them
        combined_rect = Square(side_length=0.8, color=ORANGE, fill_opacity=0.7).move_to(plus_sign.get_center())
        combined_label = Text("x + F(x)", font_size=16).move_to(combined_rect)
        combined_group = VGroup(combined_rect, combined_label)
        self.play(
            ReplacementTransform(VGroup(processed_group, residual_vec, plus_sign), combined_group),
            run_time=0.5
        )
        # 5. Layer Normalization
        # Move into Norm layer and stabilize
        final_rect = Square(side_length=0.8, color=GREEN_E, fill_opacity=0.9).move_to(norm_layer.get_center())
        final_label = Text("Stable", font_size=18, color=WHITE).move_to(final_rect)
        final_group = VGroup(final_rect, final_label)
        self.play(combined_group.animate.move_to(norm_layer.get_center()), run_time=0.8)
        self.play(
            ReplacementTransform(combined_group, final_group),
            norm_layer.animate.set_fill(opacity=0.4), # Highlight the norm layer activation
            run_time=0.8
        )
        self.wait(1)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
