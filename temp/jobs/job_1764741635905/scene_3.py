
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("SLO 3: Input Embeddings and Ve", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Create text objects representing input tokens
        token1 = Text("Thinking", font_size=36, color=BLUE).shift(LEFT * 2)
        token2 = Text("Machines", font_size=36, color=TEAL).shift(RIGHT * 2)
        # Create embedding visualizations (stacks of rectangles representing vector values)
        def create_embedding_stack(color, pos):
            stack = VGroup(*[
                Rectangle(width=1.0, height=0.5).set_stroke(WHITE, 1).set_fill(color, opacity=(i+1)/5)
                for i in range(4)
            ])
            stack.arrange(DOWN, buff=0)
            stack.move_to(pos)
            return stack
        emb1 = create_embedding_stack(BLUE, LEFT * 2 + DOWN * 0.5)
        emb2 = create_embedding_stack(TEAL, RIGHT * 2 + DOWN * 0.5)
        # Define the Vector Space (Axes)
        axes = Axes(
            x_range=[-1, 5], y_range=[-1, 5],
            x_length=6, y_length=6,
            axis_config={"include_tip": True, "color": GREY}
        )
        # Define Vectors corresponding to the tokens in the space
        vec1 = Arrow(axes.c2p(0,0), axes.c2p(1, 4), color=BLUE, buff=0, stroke_width=4)
        vec2 = Arrow(axes.c2p(0,0), axes.c2p(4, 1), color=TEAL, buff=0, stroke_width=4)
        # Define final label positions
        label1 = token1.copy().scale(0.7).next_to(vec1.get_end(), UP)
        label2 = token2.copy().scale(0.7).next_to(vec2.get_end(), RIGHT)
        # ANIMATION SEQUENCE
        # 1. Show raw text inputs
        self.play(Write(token1), Write(token2), run_time=1)
        # 2. Transform to Input Embeddings (Discrete -> Dense Vector)
        self.play(
            token1.animate.next_to(emb1, UP),
            token2.animate.next_to(emb2, UP),
            Create(emb1),
            Create(emb2),
            run_time=1.5
        )
        # 3. Map to Vector Space (Geometric Representation)
        self.play(
            Create(axes),
            ReplacementTransform(emb1, vec1),
            ReplacementTransform(emb2, vec2),
            Transform(token1, label1),
            Transform(token2, label2),
            run_time=2.5
        )
        self.wait(2)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
