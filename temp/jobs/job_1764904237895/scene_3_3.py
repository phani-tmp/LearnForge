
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
        # Create title text
        title = Text("Random Forest Classifier", font_size=36, color=BLUE).to_edge(UP)
        # --- TREE GENERATION HELPER ---
        def create_tree(center_point, color):
            # Nodes
            root = Dot(point=center_point, color=color, radius=0.12)
            # Layer 1
            l1_left = Dot(point=center_point + DL * 0.8 + LEFT * 0.3, color=color, radius=0.1)
            l1_right = Dot(point=center_point + DR * 0.8 + RIGHT * 0.3, color=color, radius=0.1)
            # Layer 2 (Leaves)
            l2_ll = Dot(point=l1_left.get_center() + DL * 0.6 + LEFT * 0.1, color=color, radius=0.08)
            l2_lr = Dot(point=l1_left.get_center() + DR * 0.6 + RIGHT * 0.1, color=color, radius=0.08)
            l2_rl = Dot(point=l1_right.get_center() + DL * 0.6 + LEFT * 0.1, color=color, radius=0.08)
            l2_rr = Dot(point=l1_right.get_center() + DR * 0.6 + RIGHT * 0.1, color=color, radius=0.08)
            # Edges
            edge_1 = Line(root.get_center(), l1_left.get_center(), color=color, stroke_width=2)
            edge_2 = Line(root.get_center(), l1_right.get_center(), color=color, stroke_width=2)
            edge_3 = Line(l1_left.get_center(), l2_ll.get_center(), color=color, stroke_width=2)
            edge_4 = Line(l1_left.get_center(), l2_lr.get_center(), color=color, stroke_width=2)
            edge_5 = Line(l1_right.get_center(), l2_rl.get_center(), color=color, stroke_width=2)
            edge_6 = Line(l1_right.get_center(), l2_rr.get_center(), color=color, stroke_width=2)
            # Grouping
            nodes = VGroup(root, l1_left, l1_right, l2_ll, l2_lr, l2_rl, l2_rr)
            edges = VGroup(edge_1, edge_2, edge_3, edge_4, edge_5, edge_6)
            leaves = VGroup(l2_ll, l2_lr, l2_rl, l2_rr)
            return VGroup(edges, nodes), leaves, root
        # --- SCENE SETUP ---
        # Create 3 Trees positioned horizontally
        # Using BLUE/GREEN to stay within color constraints
        tree_left_grp, leaves_left, root_left = create_tree(LEFT * 4 + UP * 1.5, BLUE)
        tree_mid_grp, leaves_mid, root_mid = create_tree(UP * 1.5, GREEN)
        tree_right_grp, leaves_right, root_right = create_tree(RIGHT * 4 + UP * 1.5, BLUE)
        forest = VGroup(tree_left_grp, tree_mid_grp, tree_right_grp)
        roots = VGroup(root_left, root_mid, root_right)
        all_leaves = VGroup(leaves_left, leaves_mid, leaves_right)
        # Data Streams (Small dots above the trees)
        data_dots = VGroup()
        for i in range(15):
            # FIXED: Replaced SmallDot with Dot and small radius
            d = Dot(color=YELLOW, radius=0.06)
            # Randomize start positions above the screen
            start_x = (i - 7) * 0.8
            d.move_to(UP * 4 + RIGHT * start_x)
            data_dots.add(d)
        # Output Box
        output_box = Rectangle(width=4, height=1, color=WHITE, fill_opacity=0.1)
        output_box.move_to(DOWN * 2.5)
        output_text = Text("Risk Assessment", font_size=24).move_to(output_box.get_center())
        output_group = VGroup(output_box, output_text)
        # Convergence Lines (from leaves to output box)
        convergence_lines = VGroup()
        for leaf in all_leaves:
            # Select random leaves to draw lines from to avoid clutter
            for sub_leaf in leaf:
                line = Line(sub_leaf.get_center(), output_box.get_top(), stroke_width=1, stroke_opacity=0.5, color=WHITE)
                convergence_lines.add(line)
        # --- ANIMATION SEQUENCE (approx 13s) ---
        # 1. Intro Title and Roots (2s)
        self.play(Write(title), run_time=1)
        self.play(FadeIn(roots, scale=0.5), run_time=1)
        # 2. Grow the Forest (3s)
        # Animate edges growing out
        self.play(
            Create(tree_left_grp[0]),
            Create(tree_mid_grp[0]),
            Create(tree_right_grp[0]),
            FadeIn(tree_left_grp[1]),
            FadeIn(tree_mid_grp[1]),
            FadeIn(tree_right_grp[1]),
            run_time=3
        )
        # 3. Data Flow (Process) (3s)
        # Move data dots to roots, then fade them as they "enter" the logic
        self.play(
            data_dots.animate.arrange(RIGHT, buff=0.2).move_to(UP*3.5),
            run_time=0.5
        )
        # Split data into 3 groups to go to roots
        data_left = data_dots[0:5]
        data_mid = data_dots[5:10]
        data_right = data_dots[10:15]
        self.play(
            data_left.animate.move_to(root_left.get_center()),
            data_mid.animate.move_to(root_mid.get_center()),
            data_right.animate.move_to(root_right.get_center()),
            run_time=1.5,
            rate_func=linear
        )
        # Flash the trees to simulate processing
        self.play(
            FadeOut(data_dots),
            forest.animate.set_color(YELLOW).set_stroke(width=4),
            run_time=0.5
        )
        self.play(
            forest.animate.set_color_by_gradient(BLUE, GREEN, BLUE).set_stroke(width=2),
            run_time=0.5
        )
        # 4. Convergence and Output (4s)
        # Show lines converging from bottom of trees to the single output
        self.play(
            Create(convergence_lines),
            run_time=1.5
        )
        # Transform lines into the final box
        self.play(
            ReplacementTransform(convergence_lines, output_box),
            Write(output_text),
            run_time=1.5
        )
        # Final highlight
        self.play(
            Indicate(output_text, color=YELLOW),
            run_time=1.0
        )
        self.wait(0.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 12.956
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
