
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("SLO 4: Input Processing: From ", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # 1. Create Input Tokens (Text objects)
        word1 = Text("Thinking", font_size=36)
        word2 = Text("Machines", font_size=36)
        words = VGroup(word1, word2).arrange(RIGHT, buff=2).shift(UP * 2.5)
        # 2. Visualize Tokenization (Boxes)
        box1 = SurroundingRectangle(word1, color=BLUE, buff=0.2)
        box2 = SurroundingRectangle(word2, color=BLUE, buff=0.2)
        token_label = Text("Tokens", font_size=24, color=BLUE).next_to(words, UP)
        # 3. Define Embedding Vectors (Geometric representation of data)
        # Using stacks of rectangles with varying opacity to imply numerical values
        def create_embedding_stack(color, location):
            stack = VGroup(*[
                Rectangle(
                    width=1.2, 
                    height=0.35, 
                    fill_color=color, 
                    fill_opacity=0.3 + (i * 0.15), # Gradient to simulate data variance
                    stroke_color=WHITE, 
                    stroke_width=1
                ) for i in range(6)
            ]).arrange(DOWN, buff=0)
            stack.move_to(location)
            return stack
        # Position vectors below the words
        vec1 = create_embedding_stack(TEAL, [word1.get_x(), -0.5, 0])
        vec2 = create_embedding_stack(GREEN, [word2.get_x(), -0.5, 0])
        # Arrows connecting Tokens to Embeddings
        arrow1 = Arrow(box1.get_bottom(), vec1.get_top(), color=GREY, buff=0.15)
        arrow2 = Arrow(box2.get_bottom(), vec2.get_top(), color=GREY, buff=0.15)
        # Labels for the Embedding Layer
        dim_brace = Line(vec2.get_right() + RIGHT*0.2 + UP*1.0, vec2.get_right() + RIGHT*0.2 + DOWN*1.0, color=WHITE)
        dim_text = Text("512 Dimensions", font_size=20).next_to(dim_brace, RIGHT)
        embed_label = Text("Input Embeddings", font_size=28, color=YELLOW).next_to(vec1, DOWN).shift(RIGHT * 1.6 + DOWN * 0.3)
        # --- Animation Sequence ---
        # Step 1: Show Input Tokens
        self.play(Write(words), run_time=1)
        self.play(
            Create(box1), 
            Create(box2), 
            FadeIn(token_label),
            run_time=0.8
        )
        # Step 2: Process into Embeddings
        self.play(
            GrowArrow(arrow1),
            GrowArrow(arrow2),
            run_time=0.8
        )
        # Step 3: Materialize Vectors (Transformation)
        self.play(
            ReplacementTransform(box1.copy(), vec1),
            ReplacementTransform(box2.copy(), vec2),
            run_time=1.5
        )
        # Step 4: Add Context (Dimensions)
        self.play(
            Create(dim_brace),
            Write(dim_text),
            Write(embed_label),
            run_time=1.5
        )
        self.wait(2)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
