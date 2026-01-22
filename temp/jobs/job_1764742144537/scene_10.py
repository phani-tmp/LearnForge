
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("SLO 10: Multi-Head Attention: ", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # 1. Setup: Input Embedding Vector
        # Represents the d_model dimension input
        input_block = Rectangle(height=4, width=1, color=WHITE, fill_color=GREY, fill_opacity=0.5)
        input_label = Text("Input Embedding", font_size=24).next_to(input_block, UP)
        self.play(FadeIn(input_block), Write(input_label), run_time=1)
        self.wait(0.5)
        # 2. Split into Heads (Parallelization)
        # We create 4 segments to represent the split heads
        colors = [BLUE, TEAL, GREEN, YELLOW]
        heads = VGroup(*[
            Rectangle(height=1, width=1, color=WHITE, fill_color=GREY, fill_opacity=0.5)
            for _ in range(4)
        ]).arrange(DOWN, buff=0).move_to(input_block)
        # Seamlessly swap the single block for the stack of blocks
        self.remove(input_block)
        self.add(heads)
        # Define the spread out position for parallel processing
        spread_heads = heads.copy().arrange(RIGHT, buff=1.0)
        split_text = Text("Split into Heads", font_size=24).to_edge(UP)
        self.play(
            Transform(heads, spread_heads),
            ReplacementTransform(input_label, split_text),
            run_time=1.5
        )
        # 3. Focus on Subspaces (Coloring)
        # Change colors to represent attention to different features/subspaces
        colored_heads = spread_heads.copy()
        for i, head in enumerate(colored_heads):
            head.set_fill(colors[i], opacity=0.8)
        subspace_text = Text("Focus on Different Subspaces", font_size=24).to_edge(UP)
        # Create labels for each head
        head_labels = VGroup()
        for i, head in enumerate(colored_heads):
            lbl = Text(f"Head {i+1}", font_size=16).next_to(head, DOWN)
            head_labels.add(lbl)
        self.play(
            Transform(heads, colored_heads),
            ReplacementTransform(split_text, subspace_text),
            Write(head_labels),
            run_time=1.5
        )
        # 4. Concatenate Output
        # Bring the heads back together into a single column
        final_stack = colored_heads.copy().arrange(DOWN, buff=0)
        output_label = Text("Concatenated Output", font_size=24).next_to(final_stack, UP)
        self.play(
            Transform(heads, final_stack),
            FadeOut(subspace_text),
            FadeOut(head_labels),
            FadeIn(output_label),
            run_time=1.5
        )
        self.wait(1)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
