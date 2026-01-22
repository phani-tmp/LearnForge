
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Illustrate Multi-Head Attentio", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # 1. Setup: Input Embedding
        input_emb = Rectangle(height=0.5, width=4, fill_color=GREY, fill_opacity=0.5, stroke_color=WHITE)
        input_emb.to_edge(DOWN, buff=1)
        input_label = Text("Input Embedding", font_size=20).next_to(input_emb, DOWN)
        self.play(FadeIn(input_emb), Write(input_label), run_time=1)
        # 2. Setup: Multiple Heads (Distinct Colors for distinct relationships)
        # Colors represent: Syntax, Semantics, Coreference, etc.
        colors = [BLUE, RED, GREEN, YELLOW]
        meanings = ["Syntax", "Semantics", "Ref", "Context"]
        heads = VGroup()
        head_labels = VGroup()
        for i, (col, text) in enumerate(zip(colors, meanings)):
            # Create the head block
            head = Rectangle(height=0.8, width=0.8, fill_color=col, fill_opacity=0.8, stroke_width=0)
            # Create the label describing the relationship
            lbl = Text(text, font_size=14, color=col).next_to(head, UP, buff=0.1)
            heads.add(head)
            head_labels.add(lbl)
        heads.arrange(RIGHT, buff=0.5).move_to(UP * 0.5)
        # Align labels to the arranged heads
        for head, lbl in zip(heads, head_labels):
            lbl.next_to(head, UP, buff=0.1)
        # 3. Animation: Parallel Processing (Split)
        # Arrows from input to heads
        arrows = VGroup(*[
            Arrow(start=input_emb.get_top(), end=h.get_bottom(), color=GREY_B, stroke_width=2)
            for h in heads
        ])
        self.play(
            LaggedStart(
                *[Create(a) for a in arrows],
                *[GrowFromCenter(h) for h in heads],
                lag_ratio=0.1
            ),
            run_time=1.5
        )
        # 4. Animation: Capture Linguistic Relationships
        # Flash labels to emphasize distinct roles
        self.play(Write(head_labels), run_time=1)
        self.wait(0.5)
        # 5. Animation: Concatenation
        # Remove arrows and labels, move heads together
        concat_block = VGroup(*[h.copy() for h in heads])
        concat_block.arrange(RIGHT, buff=0).move_to(heads.get_center())
        self.play(
            FadeOut(arrows),
            FadeOut(head_labels),
            FadeOut(input_emb), 
            FadeOut(input_label),
            Transform(heads, concat_block),
            run_time=1.5
        )
        concat_text = Text("Concatenate", font_size=18).next_to(heads, DOWN)
        self.play(FadeIn(concat_text), run_time=0.5)
        # 6. Animation: Linear Projection
        # Transform the multi-colored block into a unified output vector
        final_output = Rectangle(height=0.5, width=4, fill_color=PURPLE, fill_opacity=1, stroke_color=WHITE)
        final_output.move_to(heads.get_center() + UP * 1.5)
        projection_arrow = Arrow(heads.get_top(), final_output.get_bottom(), color=WHITE)
        wo_label = MathTex("W_O").next_to(projection_arrow, RIGHT)
        final_label = Text("Projected Output", font_size=20).next_to(final_output, UP)
        self.play(
            FadeOut(concat_text),
            Create(projection_arrow),
            Write(wo_label),
            TransformFromCopy(heads, final_output),
            run_time=1.5
        )
        self.play(Write(final_label), run_time=1)
        self.wait(1)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
