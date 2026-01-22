
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Scene 3: Computing the Weighte", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Setup: Define data representations
        # Column 1: Raw Similarity Scores
        score_label = Text("Scores", font_size=24, color=WHITE).move_to(LEFT * 5 + UP * 2)
        scores = VGroup(
            Text("10.0", font_size=36, color=RED),
            Text("5.0", font_size=36, color=YELLOW),
            Text("1.0", font_size=36, color=BLUE)
        ).arrange(DOWN, buff=0.8).next_to(score_label, DOWN)
        # Operation: Softmax Label
        arrow_1 = Arrow(start=LEFT*3, end=LEFT*1, color=WHITE)
        softmax_text = Text("Softmax", font_size=24, color=GREEN).next_to(arrow_1, UP)
        # Column 2: Calculated Weights (Probabilities)
        weight_label = Text("Weights", font_size=24, color=WHITE).move_to(UP * 2)
        weights = VGroup(
            Text("80%", font_size=36, color=RED),
            Text("15%", font_size=36, color=YELLOW),
            Text("5%", font_size=36, color=BLUE)
        ).arrange(DOWN, buff=0.8).next_to(weight_label, DOWN)
        # Column 3: Value Vectors (represented as Rectangles)
        val_label = Text("Values", font_size=24, color=WHITE).move_to(RIGHT * 2.5 + UP * 2)
        values = VGroup(
            Rectangle(height=0.6, width=1.5, color=RED, fill_opacity=0.3),
            Rectangle(height=0.6, width=1.5, color=YELLOW, fill_opacity=0.3),
            Rectangle(height=0.6, width=1.5, color=BLUE, fill_opacity=0.3)
        ).arrange(DOWN, buff=0.8).next_to(val_label, DOWN)
        # Final Result: Context Vector
        arrow_2 = Arrow(start=RIGHT*3.5, end=RIGHT*5, color=WHITE)
        final_vec = Rectangle(height=2.5, width=1.5, color=GREEN, fill_opacity=0.8).move_to(RIGHT * 6)
        final_label = Text("Context\nVector", font_size=20, color=WHITE).next_to(final_vec, DOWN)
        # Animation Sequence (approx 7 seconds)
        # 1. Show Raw Scores (1s)
        self.play(Write(score_label), FadeIn(scores), run_time=1)
        # 2. Apply Softmax to get Weights (2s)
        self.play(Create(arrow_1), Write(softmax_text))
        self.play(
            Transform(score_label, weight_label),
            Transform(scores, weights),
            run_time=1.5
        )
        # 3. Reveal Value Vectors corresponding to weights (1s)
        self.play(FadeIn(val_label), FadeIn(values), run_time=1)
        # 4. Weighted Sum: Merge Weights and Values into Context Vector (2.5s)
        self.play(
            Create(arrow_2),
            # Visually imply the weights are scaling the values and merging
            Transform(scores, final_vec), # Transforming the previous 'weights' object
            Transform(values, final_vec),
            Write(final_label),
            run_time=2.5
        )
        self.wait(0.5)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
