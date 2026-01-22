
from manim import *
import numpy as np
import random
import math

# Optional imports (will work if installed)
try:
    from manim_physics import *
except ImportError:
    pass
try:
    from manim_ml.neural_network import NeuralNetwork, FeedForwardLayer
except ImportError:
    pass
try:
    from manim_chemistry import *
except ImportError:
    pass

class MyScene(MovingCameraScene):
    def construct(self):
        # NO HEADER - Handled by UI
        
        # Main Content
        # Create Patient File Icons
        def create_file_icon():
            paper = Rectangle(height=0.5, width=0.4, fill_color=WHITE, fill_opacity=1, stroke_color=GREY, stroke_width=2)
            lines = VGroup(*[
                Line(start=LEFT*0.12, end=RIGHT*0.12, stroke_width=2, color=GREY_D).shift(UP*0.1 - i*0.1)
                for i in range(3)
            ])
            return VGroup(paper, lines)
        # Create Tree Icons
        def create_tree():
            trunk = Rectangle(width=0.2, height=0.4, fill_color="#5D4037", fill_opacity=1, stroke_width=0)
            canopy_1 = Triangle(fill_color=GREEN_D, fill_opacity=1, stroke_width=0).scale(0.5).shift(UP*0.2)
            canopy_2 = Triangle(fill_color=GREEN, fill_opacity=1, stroke_width=0).scale(0.4).shift(UP*0.4)
            return VGroup(trunk, canopy_1, canopy_2)
        # 1. Setup Patient Data Grid
        files = VGroup(*[create_file_icon() for _ in range(12)])
        files.arrange_in_grid(rows=3, cols=4, buff=0.2)
        files.shift(UP * 2)
        data_label = Text("Patient Data", font_size=24, color=WHITE).next_to(files, UP)
        # 2. Setup Forest
        tree_1 = create_tree()
        tree_2 = create_tree()
        tree_3 = create_tree()
        forest = VGroup(tree_1, tree_2, tree_3).arrange(RIGHT, buff=2.5).shift(DOWN * 2)
        # ANIMATION START (0s)
        self.play(
            Write(data_label),
            FadeIn(files, shift=DOWN),
            run_time=1.5
        )
        # Show shuffling/randomness
        swaps = [
            (files[0], files[11]),
            (files[1], files[10]),
            (files[4], files[7])
        ]
        self.play(
            *[CyclicReplace(p1, p2) for p1, p2 in swaps],
            run_time=1.5
        )
        # Bring in the Forest
        self.play(FadeIn(forest, shift=UP), run_time=1.0)
        # 3. Distribution (Bagging/Subsetting)
        # Subset 1 -> Tree 1 (Blue tint)
        subset_1_indices = [0, 1, 4, 5]
        subset_1 = VGroup(*[files[i].copy() for i in subset_1_indices])
        subset_1.generate_target()
        for obj in subset_1.target:
            obj.set_color(BLUE)
        # Fixed: Replaced arrange(GRID, ...) with arrange_in_grid(...)
        subset_1.target.arrange_in_grid(rows=2, buff=0.1).scale(0.5).next_to(tree_1, UP, buff=0.2)
        # Subset 2 -> Tree 2 (Red tint)
        subset_2_indices = [2, 3, 6, 7]
        subset_2 = VGroup(*[files[i].copy() for i in subset_2_indices])
        subset_2.generate_target()
        for obj in subset_2.target:
            obj.set_color(RED)
        # Fixed: Replaced arrange(GRID, ...) with arrange_in_grid(...)
        subset_2.target.arrange_in_grid(rows=2, buff=0.1).scale(0.5).next_to(tree_2, UP, buff=0.2)
        # Subset 3 -> Tree 3 (Yellow tint)
        subset_3_indices = [8, 9, 10, 11]
        subset_3 = VGroup(*[files[i].copy() for i in subset_3_indices])
        subset_3.generate_target()
        for obj in subset_3.target:
            obj.set_color(YELLOW)
        # Fixed: Replaced arrange(GRID, ...) with arrange_in_grid(...)
        subset_3.target.arrange_in_grid(rows=2, buff=0.1).scale(0.5).next_to(tree_3, UP, buff=0.2)
        self.play(
            MoveToTarget(subset_1),
            MoveToTarget(subset_2),
            MoveToTarget(subset_3),
            run_time=3.0
        )
        # 4. Learning/Processing
        self.play(
            FadeOut(subset_1, scale=0.1, target_position=tree_1.get_center()),
            FadeOut(subset_2, scale=0.1, target_position=tree_2.get_center()),
            FadeOut(subset_3, scale=0.1, target_position=tree_3.get_center()),
            tree_1[1].animate.set_color(BLUE_E),
            tree_1[2].animate.set_color(BLUE),
            tree_2[1].animate.set_color(RED_E),
            tree_2[2].animate.set_color(RED),
            tree_3[1].animate.set_color(YELLOW_E),
            tree_3[2].animate.set_color(YELLOW),
            run_time=2.0
        )
        # Labels for diversity
        label_1 = Text("Subset A", font_size=16, color=BLUE).next_to(tree_1, DOWN)
        label_2 = Text("Subset B", font_size=16, color=RED).next_to(tree_2, DOWN)
        label_3 = Text("Subset C", font_size=16, color=YELLOW).next_to(tree_3, DOWN)
        self.play(
            Write(label_1),
            Write(label_2),
            Write(label_3),
            run_time=1.5
        )
        # Final Pulse
        self.play(
            Indicate(tree_1, color=BLUE_B, scale_factor=1.1),
            Indicate(tree_2, color=RED_B, scale_factor=1.1),
            Indicate(tree_3, color=YELLOW_B, scale_factor=1.1),
            run_time=2.0
        )
        self.wait(2)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 14.492
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
