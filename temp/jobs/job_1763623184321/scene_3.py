
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Demonstrate the synthesis of a", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Title of the visualization
        title = Text("Weighted Aggregation of Values", font_size=36, color=WHITE)
        title.to_edge(UP)
        # 1. Setup: Create Value Vectors (Squares) and Attention Scores (Text)
        # We use 3 vectors. The middle one has high attention (0.8).
        score_1 = Text("Score: Low", font_size=24, color=BLUE).move_to(LEFT * 3 + UP * 0.5)
        score_2 = Text("Score: High", font_size=24, color=GREEN).move_to(UP * 0.5)
        score_3 = Text("Score: Low", font_size=24, color=RED).move_to(RIGHT * 3 + UP * 0.5)
        val_1 = Square(side_length=1.5, color=BLUE, fill_opacity=0.5).next_to(score_1, DOWN)
        val_2 = Square(side_length=1.5, color=GREEN, fill_opacity=0.5).next_to(score_2, DOWN)
        val_3 = Square(side_length=1.5, color=RED, fill_opacity=0.5).next_to(score_3, DOWN)
        # Label the squares as Value Vectors
        label_v1 = Text("Value 1", font_size=20).move_to(val_1)
        label_v2 = Text("Value 2", font_size=20).move_to(val_2)
        label_v3 = Text("Value 3", font_size=20).move_to(val_3)
        # Group for easier animation
        group_1 = VGroup(score_1, val_1, label_v1)
        group_2 = VGroup(score_2, val_2, label_v2)
        group_3 = VGroup(score_3, val_3, label_v3)
        # Animation Phase 1: Introduction (1.5s)
        self.play(Write(title), run_time=0.5)
        self.play(
            FadeIn(group_1), 
            FadeIn(group_2), 
            FadeIn(group_3), 
            run_time=1.0
        )
        # Animation Phase 2: Weighting (Scaling based on scores) (2.0s)
        # High score stays big, low scores shrink
        self.play(
            val_1.animate.scale(0.3), label_v1.animate.scale(0.3),
            val_2.animate.scale(1.1), label_v2.animate.scale(1.1), # Dominant
            val_3.animate.scale(0.3), label_v3.animate.scale(0.3),
            run_time=2.0
        )
        # Animation Phase 3: Aggregation (Merging) (2.0s)
        # Move everything to the center to form the context
        target_pos = DOWN * 1.5
        final_box = Square(side_length=2, color=GREEN, fill_opacity=0.8).move_to(target_pos)
        final_label = Text("Context Vector", font_size=30, color=WHITE).next_to(final_box, DOWN)
        self.play(
            FadeOut(score_1), FadeOut(score_2), FadeOut(score_3),
            val_1.animate.move_to(target_pos), label_v1.animate.move_to(target_pos),
            val_2.animate.move_to(target_pos), label_v2.animate.move_to(target_pos),
            val_3.animate.move_to(target_pos), label_v3.animate.move_to(target_pos),
            run_time=1.5
        )
        # Animation Phase 4: Synthesis (Final Transformation) (1.5s)
        # Transform the pile of vectors into the final clean representation
        all_vectors = VGroup(val_1, val_2, val_3, label_v1, label_v2, label_v3)
        self.play(
            Transform(all_vectors, final_box),
            Write(final_label),
            run_time=1.5
        )
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
