
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("SLO 9: Multi-Head Attention: L", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # 1. Setup Input Representation
        # We represent the model dimension (d_model) as a single wide block
        input_block = Rectangle(width=4, height=0.8, color=BLUE, fill_opacity=0.5)
        input_label = Text("Input Embedding", font_size=32).next_to(input_block, UP)
        self.play(Create(input_block), Write(input_label), run_time=1)
        # 2. Split into Multi-Heads
        # The input is projected into h different heads (subspaces)
        colors = [BLUE, TEAL, GREEN, YELLOW]
        heads = VGroup(*[
            Rectangle(width=0.8, height=0.8, color=c, fill_opacity=0.8) 
            for c in colors
        ]).arrange(RIGHT, buff=0.5)
        split_label = Text("Split into Heads", font_size=32).move_to(input_label)
        self.play(
            ReplacementTransform(input_block, heads),
            ReplacementTransform(input_label, split_label),
            run_time=1.5
        )
        # 3. Visualize Different Representation Subspaces
        # Create a dummy sequence (dots) to show what the heads are looking at
        sequence_dots = VGroup(*[
            Circle(radius=0.1, color=GREY, fill_opacity=0.5) for _ in range(10)
        ]).arrange(RIGHT, buff=0.3).shift(DOWN * 2)
        # Create arrows from heads to different parts of the sequence
        # This illustrates that each head learns to focus on different information
        arrows = VGroup()
        target_indices = [1, 8, 3, 6] # Random indices to show diversity
        for i, head in enumerate(heads):
            target = sequence_dots[target_indices[i]]
            # Match arrow color to head color
            arrow = Arrow(start=head.get_bottom(), end=target.get_top(), color=colors[i], buff=0.1, stroke_width=4)
            arrows.add(arrow)
        subspace_text = Text("Learning Different Subspaces", font_size=24).next_to(sequence_dots, DOWN)
        self.play(FadeIn(sequence_dots))
        self.play(
            LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=0.2),
            Write(subspace_text),
            run_time=2
        )
        self.wait(1)
        # 4. Concatenate
        # The heads are concatenated back together into a single representation
        concat_block = VGroup(*[
            Rectangle(width=1, height=0.8, color=c, fill_opacity=0.8) 
            for c in colors
        ]).arrange(RIGHT, buff=0).move_to(heads.get_center())
        final_label = Text("Concatenate Outputs", font_size=32).move_to(split_label)
        self.play(
            FadeOut(arrows),
            FadeOut(sequence_dots),
            FadeOut(subspace_text),
            ReplacementTransform(heads, concat_block),
            ReplacementTransform(split_label, final_label),
            run_time=1.5
        )
        self.wait(1)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
