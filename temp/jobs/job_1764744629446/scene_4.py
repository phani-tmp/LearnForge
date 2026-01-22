
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("SLO 4: Input Representation: E", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # SLO 4: Input Representation: Embeddings and Vector Space
        # Visualization of converting a token into a numerical vector and placing it in a semantic space.
        # 1. Setup Input Token
        # We start with the raw text input "Attention".
        input_text = Text("Attention", font_size=50, color=BLUE)
        input_box = SurroundingRectangle(input_text, color=BLUE, buff=0.3)
        input_group = VGroup(input_box, input_text)
        self.play(FadeIn(input_group, scale=0.8), run_time=1.5)
        self.wait(0.5)
        # 2. Transformation to Embedding (Vector)
        # Move input to the left to make room for the vector representation.
        # Create a vertical column of numbers representing the embedding.
        vector_vals = ["0.12", "-0.8", "0.45", "...", "0.03"]
        vector_rects = VGroup()
        vector_nums = VGroup()
        # Build the vector stack visually
        start_y = 1.5
        for i, val in enumerate(vector_vals):
            rect = Rectangle(width=1.8, height=0.6, color=TEAL)
            rect.move_to(RIGHT * 3 + UP * (start_y - i * 0.6))
            num = Text(val, font_size=24, color=WHITE)
            num.move_to(rect.get_center())
            vector_rects.add(rect)
            vector_nums.add(num)
        vector_group = VGroup(vector_rects, vector_nums)
        arrow_map = Arrow(start=LEFT * 0.5, end=RIGHT * 2, color=YELLOW)
        # Animate the mapping process
        self.play(
            input_group.animate.move_to(LEFT * 4),
            Create(arrow_map),
            FadeIn(vector_group, shift=LEFT),
            run_time=2.0
        )
        # Label the embedding
        embed_label = Text("Embedding Vector", font_size=28, color=YELLOW)
        embed_label.next_to(vector_group, UP)
        self.play(Write(embed_label), run_time=1.0)
        self.wait(0.5)
        # 3. Transition to Vector Space
        # Clear the abstract representation to show the geometric interpretation.
        self.play(
            FadeOut(input_group),
            FadeOut(arrow_map),
            FadeOut(vector_group),
            FadeOut(embed_label),
            run_time=1.0
        )
        # Create 2D Axes to represent the high-dimensional vector space
        axes = Axes(
            x_range=[-2, 2, 1],
            y_range=[-2, 2, 1],
            x_length=6,
            y_length=6,
            axis_config={"color": GREY, "include_tip": False},
        )
        axis_label_x = Text("Dimension 1", font_size=16, color=GREY).next_to(axes.x_axis, DOWN)
        axis_label_y = Text("Dimension 2", font_size=16, color=GREY).next_to(axes.y_axis, LEFT).rotate(90 * DEGREES)
        self.play(Create(axes), FadeIn(axis_label_x), FadeIn(axis_label_y), run_time=1.5)
        # 4. Plotting Vectors
        # Show "Attention" as a vector in this space
        vec_attn = Arrow(start=axes.c2p(0, 0), end=axes.c2p(1.2, 1.0), color=BLUE, buff=0)
        label_attn = Text("Attention", font_size=24, color=BLUE).next_to(vec_attn.get_end(), UP + RIGHT, buff=0.1)
        self.play(GrowArrow(vec_attn), Write(label_attn), run_time=1.5)
        # Show a semantically similar word ("Focus") nearby
        vec_focus = Arrow(start=axes.c2p(0, 0), end=axes.c2p(1.3, 0.8), color=GREEN, buff=0)
        label_focus = Text("Focus", font_size=24, color=GREEN).next_to(vec_focus.get_end(), RIGHT, buff=0.1)
        # Show a semantically different word ("Pizza") far away
        vec_pizza = Arrow(start=axes.c2p(0, 0), end=axes.c2p(-1.0, -1.5), color=RED, buff=0)
        label_pizza = Text("Pizza", font_size=24, color=RED).next_to(vec_pizza.get_end(), DOWN, buff=0.1)
        self.play(
            FadeIn(vec_focus), Write(label_focus),
            FadeIn(vec_pizza), Write(label_pizza),
            run_time=2.5
        )
        # Final pause to synchronize timing
        self.wait(1.72)
        
        # Dynamic Duration Hold
        # We wait for the specific audio duration passed by the engine
        self.wait(13.72)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
