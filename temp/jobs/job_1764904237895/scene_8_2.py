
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
        # Helper function to create a decision tree graphic
        def create_decision_tree(color=BLUE, scale_val=1.0):
            # Nodes
            root = Circle(radius=0.3, color=color, fill_opacity=0.2).move_to(UP * 1.5)
            node_l = Circle(radius=0.3, color=color, fill_opacity=0.2).move_to(UP * 0.0 + LEFT * 1.5)
            node_r = Circle(radius=0.3, color=color, fill_opacity=0.2).move_to(UP * 0.0 + RIGHT * 1.5)
            leaf_ll = Square(side_length=0.4, color=color, fill_opacity=0.2).move_to(DOWN * 1.5 + LEFT * 2.2)
            leaf_lr = Square(side_length=0.4, color=color, fill_opacity=0.2).move_to(DOWN * 1.5 + LEFT * 0.8)
            leaf_rl = Square(side_length=0.4, color=color, fill_opacity=0.2).move_to(DOWN * 1.5 + RIGHT * 0.8)
            leaf_rr = Square(side_length=0.4, color=color, fill_opacity=0.2).move_to(DOWN * 1.5 + RIGHT * 2.2)
            # Edges
            line_l = Line(root.get_bottom(), node_l.get_top(), color=color)
            line_r = Line(root.get_bottom(), node_r.get_top(), color=color)
            line_ll = Line(node_l.get_bottom(), leaf_ll.get_top(), color=color)
            line_lr = Line(node_l.get_bottom(), leaf_lr.get_top(), color=color)
            line_rl = Line(node_r.get_bottom(), leaf_rl.get_top(), color=color)
            line_rr = Line(node_r.get_bottom(), leaf_rr.get_top(), color=color)
            tree_group = VGroup(
                line_l, line_r, line_ll, line_lr, line_rl, line_rr,
                root, node_l, node_r, leaf_ll, leaf_lr, leaf_rl, leaf_rr
            )
            tree_group.scale(scale_val)
            return tree_group
        # 1. Initial State: Single Tree
        single_tree = create_decision_tree(color=TEAL, scale_val=1.2)
        single_tree.move_to(ORIGIN)
        # Labels
        label_unstable = Text("Unstable / Biased", font_size=36, color=RED).next_to(single_tree, UP)
        label_ensemble = Text("Ensemble Learning", font_size=40, color=BLUE).to_edge(UP)
        label_rf = Text("Random Forest", font_size=32, color=GREEN).next_to(label_ensemble, DOWN)
        # ANIMATION START
        # Scene 1: The unstable single tree (0s - 4s)
        self.add(single_tree)
        self.wait(0.5)
        # Flicker effect: Rapidly change opacity/color and wiggle
        self.play(
            single_tree.animate.set_color(RED),
            Write(label_unstable),
            Wiggle(single_tree, rotation_angle=0.05 * PI, n_wiggles=6, scale_value=1.1),
            run_time=3.5
        )
        # Scene 2: Pull back and reveal empty space (4s - 7s)
        # Reset color to indicate it's just one of many now, shrink it
        self.play(
            FadeOut(label_unstable),
            single_tree.animate.set_color(TEAL).scale(0.25).move_to(ORIGIN),
            run_time=2.0
        )
        # Scene 3: Ensemble Learning / Random Forest (7s - 12.788s)
        # Create a grid of trees to represent the forest
        forest_group = VGroup()
        positions = [
            UL * 2 + LEFT, UL * 2 + RIGHT, 
            UP * 2, 
            LEFT * 3, RIGHT * 3,
            DL * 2 + LEFT, DL * 2 + RIGHT,
            DOWN * 2
        ]
        # Add the original tree to the group conceptually (it's already at origin)
        # We will spawn others around it
        new_trees = VGroup()
        for pos in positions:
            t = create_decision_tree(color=GREEN, scale_val=0.3) # 1.2 * 0.25 = 0.3
            t.move_to(pos)
            new_trees.add(t)
        forest_group.add(single_tree, new_trees)
        # Animate the appearance of the forest
        self.play(
            FadeIn(new_trees, shift=OUT),
            Write(label_ensemble),
            run_time=2.5
        )
        # Connect them to show they are a group/network
        connections = VGroup()
        for tree in new_trees:
            # Draw faint lines to the center tree
            line = Line(tree.get_center(), single_tree.get_center(), color=GREY, stroke_opacity=0.5)
            connections.add(line)
        self.play(
            Create(connections),
            Write(label_rf),
            single_tree.animate.set_color(GREEN), # Match the forest
            run_time=2.0
        )
        # Final hold to fill time
        self.wait(12.788 - 3.5 - 2.0 - 2.5 - 2.0 - 0.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 12.788
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
