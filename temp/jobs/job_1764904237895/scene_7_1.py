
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
        # ---------------------------------------------------------
        # HELPER FUNCTION: Create a stylized decision tree
        # ---------------------------------------------------------
        def create_stylized_tree(color=GREEN, scale_factor=1.0):
            # Nodes
            root = Dot(point=DOWN * 1.5, color=WHITE, radius=0.15)
            # Level 1
            l1_left = Dot(point=DL * 0.5 + LEFT * 0.5, color=BLUE, radius=0.12)
            l1_right = Dot(point=DR * 0.5 + RIGHT * 0.5, color=BLUE, radius=0.12)
            # Level 2 (Leaves)
            l2_ll = Dot(point=DL * 0.5 + LEFT * 1.5 + UP, color=color, radius=0.1)
            l2_lr = Dot(point=LEFT * 0.5 + UP, color=color, radius=0.1)
            l2_rl = Dot(point=RIGHT * 0.5 + UP, color=color, radius=0.1)
            l2_rr = Dot(point=DR * 0.5 + RIGHT * 1.5 + UP, color=color, radius=0.1)
            # Connections (Branches)
            # Root to L1
            c1 = Line(root.get_center(), l1_left.get_center(), color=GREY, stroke_width=3)
            c2 = Line(root.get_center(), l1_right.get_center(), color=GREY, stroke_width=3)
            # L1 to L2
            c3 = Line(l1_left.get_center(), l2_ll.get_center(), color=GREY, stroke_width=2)
            c4 = Line(l1_left.get_center(), l2_lr.get_center(), color=GREY, stroke_width=2)
            c5 = Line(l1_right.get_center(), l2_rl.get_center(), color=GREY, stroke_width=2)
            c6 = Line(l1_right.get_center(), l2_rr.get_center(), color=GREY, stroke_width=2)
            # Grouping
            tree_group = VGroup(
                c1, c2, c3, c4, c5, c6,
                root, l1_left, l1_right, l2_ll, l2_lr, l2_rl, l2_rr
            )
            tree_group.scale(scale_factor)
            return tree_group
        # ---------------------------------------------------------
        # SCENE SETUP
        # ---------------------------------------------------------
        # 1. The Single Decision Tree (Hero Object)
        hero_tree = create_stylized_tree(scale_factor=1.5)
        hero_tree.move_to(ORIGIN + DOWN)
        # Labels
        label_single = Text("Single Decision Maker", font_size=36, color=BLUE)
        label_single.to_edge(UP)
        label_council = Text("Council of Experts", font_size=48, color=YELLOW)
        label_council.to_edge(UP)
        # ---------------------------------------------------------
        # ANIMATION PART 1: The Sprout (0s - 5s)
        # ---------------------------------------------------------
        # Animate the text
        self.play(Write(label_single), run_time=1)
        # Animate the tree growing from the bottom up
        # We separate lines and dots for a "growth" effect
        lines = VGroup(*[x for x in hero_tree if isinstance(x, Line)])
        dots = VGroup(*[x for x in hero_tree if isinstance(x, Dot)])
        self.play(
            Create(lines, lag_ratio=0.5),
            FadeIn(dots, lag_ratio=0.5),
            run_time=3
        )
        self.wait(1)
        # ---------------------------------------------------------
        # ANIMATION PART 2: The Pull Back (5s - 9s)
        # ---------------------------------------------------------
        # Create the forest grid
        forest_group = VGroup()
        rows = 5
        cols = 9
        # Generate a grid of smaller trees
        for i in range(rows):
            for j in range(cols):
                # Randomize color slightly between Green and Teal
                c = random.choice([GREEN, TEAL, GREEN_B])
                t = create_stylized_tree(color=c, scale_factor=0.35)
                forest_group.add(t)
        forest_group.arrange_in_grid(rows=rows, cols=cols, buff=0.5)
        forest_group.move_to(ORIGIN)
        # Find the center tree in the grid to be the target for the hero tree
        target_index = (rows * cols) // 2
        target_tree = forest_group[target_index]
        # Prepare the forest (excluding the one the hero transforms into)
        forest_neighbors = VGroup(*[t for i, t in enumerate(forest_group) if i != target_index])
        # Animate: Hero tree shrinks and moves to center, Text changes
        self.play(
            ReplacementTransform(hero_tree, target_tree),
            ReplacementTransform(label_single, label_council),
            run_time=2
        )
        # ---------------------------------------------------------
        # ANIMATION PART 3: The Forest Emerges (9s - 14s)
        # ---------------------------------------------------------
        # The rest of the forest pops up rapidly around the center
        self.play(
            LaggedStart(
                *[GrowFromCenter(t) for t in forest_neighbors],
                lag_ratio=0.05
            ),
            run_time=3
        )
        # Subtle pulsing effect to show they are "thinking" together
        self.play(
            forest_group.animate.scale(1.05),
            rate_func=there_and_back,
            run_time=1.5
        )
        self.wait(0.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 14.06
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
