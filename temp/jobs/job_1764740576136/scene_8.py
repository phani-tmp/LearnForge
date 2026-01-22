
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("SLO 8: Parallelizing Focus: Th", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # 1. Setup Input Representation (d_model)
        input_block = Rectangle(height=4, width=1.2, color=GREY, fill_opacity=0.5)
        input_text = Text("Input Embedding", font_size=24).next_to(input_block, UP)
        # 2. Define Heads (Splitting the dimension)
        # Colors represent different "subspaces" or attention focuses
        head_colors = [BLUE, TEAL, GREEN, YELLOW]
        heads = VGroup(*[
            Rectangle(height=1, width=1.2, color=c, fill_opacity=0.8)
            for c in head_colors
        ]).arrange(DOWN, buff=0)
        # 3. Define Parallel State
        heads_spread = heads.copy().arrange(RIGHT, buff=1.0)
        head_labels = VGroup(*[
            Text(f"Head {i+1}", font_size=20).next_to(h, UP)
            for i, h in enumerate(heads_spread)
        ])
        # 4. Define Output (Concatenation + Linear)
        output_block = Rectangle(height=4, width=1.2, color=PURPLE, fill_opacity=0.5)
        output_text = Text("Linear Projection", font_size=24).next_to(output_block, UP)
        # --- Animation Sequence ---
        # Step 1: Show Input
        self.play(FadeIn(input_block), Write(input_text), run_time=1)
        # Step 2: Split dimensions (Mechanics: d_model -> h * d_k)
        self.play(
            ReplacementTransform(input_block, heads),
            FadeOut(input_text),
            run_time=1
        )
        # Step 3: Parallelize Focus (Mechanics: Independent Attention)
        self.play(
            Transform(heads, heads_spread),
            run_time=1.5
        )
        self.play(Write(head_labels), run_time=0.5)
        # Step 4: Visualize Processing (Heads attending to different features)
        self.play(
            *[Wiggle(h, scale_value=1.1, rotation_angle=0.02) for h in heads],
            run_time=1
        )
        # Step 5: Concatenate and Project
        self.play(
            ReplacementTransform(heads, output_block),
            FadeOut(head_labels),
            Write(output_text),
            run_time=1.5
        )
        self.wait(1)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
