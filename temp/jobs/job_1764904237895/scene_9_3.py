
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
        # SLO 9: Training Methodology: Bootstrap Sampling and Feature Selection - Part 3
        # Visualizing the impact of an outlier on a single tree vs the forest
        def create_decision_tree(location, color, style="balanced"):
            """Helper to generate a VGroup representing a decision tree."""
            # Root
            root = Dot(point=location, color=WHITE, radius=0.12)
            nodes = VGroup(root)
            edges = VGroup()
            # Level 1 Positions
            l1_left = location + DL * 1.5 + LEFT * 0.2
            l1_right = location + DR * 1.5 + RIGHT * 0.2
            if style == "outlier":
                # Asymmetrical, skewed growth due to outlier
                # Strong red path to the left
                n_l = Dot(point=l1_left, color=RED, radius=0.1)
                e_l = Line(location, l1_left, color=RED, stroke_width=4)
                # Deep skew
                l2_skew = l1_left + DOWN * 1.2
                n_skew1 = Dot(point=l2_skew, color=RED, radius=0.1)
                e_skew1 = Line(l1_left, l2_skew, color=RED, stroke_width=4)
                l3_skew = l2_skew + DR * 0.8
                n_skew2 = Dot(point=l3_skew, color=RED, radius=0.1)
                e_skew2 = Line(l2_skew, l3_skew, color=RED, stroke_width=4)
                # Weak normal branch
                n_r = Dot(point=l1_right, color=GREY, radius=0.08)
                e_r = Line(location, l1_right, color=GREY, stroke_width=2)
                nodes.add(n_l, n_skew1, n_skew2, n_r)
                edges.add(e_l, e_skew1, e_skew2, e_r)
            elif style == "balanced_1":
                # Full balanced tree
                n_l = Dot(point=l1_left, color=color, radius=0.1)
                n_r = Dot(point=l1_right, color=color, radius=0.1)
                e_l = Line(location, l1_left, color=GREY, stroke_width=3)
                e_r = Line(location, l1_right, color=GREY, stroke_width=3)
                # Level 2
                l2_ll = l1_left + DL * 0.8
                l2_lr = l1_left + DR * 0.8
                l2_rl = l1_right + DL * 0.8
                l2_rr = l1_right + DR * 0.8
                sub_nodes_pos = [l2_ll, l2_lr, l2_rl, l2_rr]
                parents = [l1_left, l1_left, l1_right, l1_right]
                nodes.add(n_l, n_r)
                edges.add(e_l, e_r)
                for pos, parent in zip(sub_nodes_pos, parents):
                    n = Dot(point=pos, color=color, radius=0.08)
                    e = Line(parent, pos, color=GREY, stroke_width=2)
                    nodes.add(n)
                    edges.add(e)
            elif style == "balanced_2":
                # Slightly different structure (diversity)
                n_l = Dot(point=l1_left, color=color, radius=0.1)
                n_r = Dot(point=l1_right, color=color, radius=0.1)
                e_l = Line(location, l1_left, color=GREY, stroke_width=3)
                e_r = Line(location, l1_right, color=GREY, stroke_width=3)
                nodes.add(n_l, n_r)
                edges.add(e_l, e_r)
                # Missing one leaf node to show variance
                l2_ll = l1_left + DL * 0.8
                l2_rl = l1_right + DL * 0.8
                l2_rr = l1_right + DR * 0.8
                sub_nodes_pos = [l2_ll, l2_rl, l2_rr]
                parents = [l1_left, l1_right, l1_right]
                for pos, parent in zip(sub_nodes_pos, parents):
                    n = Dot(point=pos, color=color, radius=0.08)
                    e = Line(parent, pos, color=GREY, stroke_width=2)
                    nodes.add(n)
                    edges.add(e)
            return VGroup(edges, nodes)
        # Define positions
        pos_left = LEFT * 4 + UP * 1.5
        pos_center = UP * 1.5
        pos_right = RIGHT * 4 + UP * 1.5
        # Create tree objects
        # Tree 1: Will become the outlier tree
        tree1_base = Dot(pos_left, color=WHITE)
        tree1_final = create_decision_tree(pos_left, RED, style="outlier")
        # Tree 2: Balanced Blue
        tree2_base = Dot(pos_center, color=WHITE)
        tree2_final = create_decision_tree(pos_center, BLUE, style="balanced_1")
        # Tree 3: Balanced Green (diverse structure)
        tree3_base = Dot(pos_right, color=WHITE)
        tree3_final = create_decision_tree(pos_right, TEAL, style="balanced_2")
        # Outlier data point
        outlier_dot = Dot(color=RED, radius=0.15).move_to(UP * 3.5 + LEFT * 6)
        outlier_label = Text("Outlier", font_size=20, color=RED).next_to(outlier_dot, UP)
        outlier_group = VGroup(outlier_dot, outlier_label)
        # Explanatory Text
        text_diversity = Text("Structural Diversity", font_size=32, color=BLUE).to_edge(DOWN, buff=1.0)
        text_robust = Text("Robust to Outliers", font_size=32, color=GREEN).next_to(text_diversity, DOWN)
        # Animation Sequence
        self.add(tree1_base, tree2_base, tree3_base)
        self.wait(1)
        # Introduce Outlier
        self.play(FadeIn(outlier_group, shift=RIGHT))
        self.wait(0.5)
        # Outlier moves to Tree 1 only
        self.play(
            outlier_group.animate.move_to(pos_left),
            run_time=1.5,
            rate_func=smooth
        )
        self.play(FadeOut(outlier_label), FadeOut(outlier_dot)) # Absorb into root
        # Grow Trees
        # Tree 1 grows skewed (RED), others grow normal (BLUE/TEAL)
        self.play(
            ReplacementTransform(tree1_base, tree1_final),
            ReplacementTransform(tree2_base, tree2_final),
            ReplacementTransform(tree3_base, tree3_final),
            run_time=3.5
        )
        # Highlight the difference
        # Indicate the red skewed branch
        skewed_branch = tree1_final[0][1] # Accessing the thick red line
        box_skew = SurroundingRectangle(tree1_final, color=RED, buff=0.2)
        box_normal = SurroundingRectangle(VGroup(tree2_final, tree3_final), color=GREEN, buff=0.2)
        self.play(Create(box_skew))
        self.play(Write(text_diversity))
        self.wait(1)
        self.play(
            Transform(box_skew, box_normal),
            text_diversity.animate.set_color(GREY)
        )
        self.play(Write(text_robust))
        # Final hold to fill time
        self.wait(3)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 13.508
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
