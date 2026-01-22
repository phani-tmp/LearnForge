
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
        # Scene: SLO 17: Clinical Workflow - Part 3 (Random Forest)
        # Duration: ~14.276 seconds
        # 1. Setup Objects
        # Create a container for the forest
        forest_group = VGroup()
        data_particles = VGroup()
        vote_indicators = VGroup()
        # Helper logic to build a single decision tree
        # We will create 3 trees manually to ensure they fit perfectly
        tree_centers = [LEFT * 4, ORIGIN, RIGHT * 4]
        tree_colors = [BLUE, TEAL, GREEN]
        paths = [] # To store the specific path nodes for each tree
        leaf_nodes = [] # To store the final leaf for each tree to light up
        for i, center in enumerate(tree_centers):
            # Tree Group
            tree = VGroup()
            # Coordinates relative to center
            # Level 0 (Root)
            root_pos = center + UP * 2
            # Level 1
            l1_left_pos = root_pos + DL * 1.5 + LEFT * 0.5
            l1_right_pos = root_pos + DR * 1.5 + RIGHT * 0.5
            # Level 2 (Leaves)
            l2_ll_pos = l1_left_pos + DL * 1.0
            l2_lr_pos = l1_left_pos + DR * 1.0
            l2_rl_pos = l1_right_pos + DL * 1.0
            l2_rr_pos = l1_right_pos + DR * 1.0
            # Nodes (Circles)
            node_radius = 0.2
            root = Circle(radius=node_radius, color=WHITE, fill_color=BLACK, fill_opacity=1).move_to(root_pos)
            l1_left = Circle(radius=node_radius, color=WHITE, fill_color=BLACK, fill_opacity=1).move_to(l1_left_pos)
            l1_right = Circle(radius=node_radius, color=WHITE, fill_color=BLACK, fill_opacity=1).move_to(l1_right_pos)
            l2_ll = Circle(radius=node_radius, color=GREY, fill_color=BLACK, fill_opacity=1).move_to(l2_ll_pos)
            l2_lr = Circle(radius=node_radius, color=GREY, fill_color=BLACK, fill_opacity=1).move_to(l2_lr_pos)
            l2_rl = Circle(radius=node_radius, color=GREY, fill_color=BLACK, fill_opacity=1).move_to(l2_rl_pos)
            l2_rr = Circle(radius=node_radius, color=GREY, fill_color=BLACK, fill_opacity=1).move_to(l2_rr_pos)
            nodes = VGroup(root, l1_left, l1_right, l2_ll, l2_lr, l2_rl, l2_rr)
            # Edges (Lines)
            edge_1 = Line(root.get_center(), l1_left.get_center(), color=GREY_B)
            edge_2 = Line(root.get_center(), l1_right.get_center(), color=GREY_B)
            edge_3 = Line(l1_left.get_center(), l2_ll.get_center(), color=GREY_C)
            edge_4 = Line(l1_left.get_center(), l2_lr.get_center(), color=GREY_C)
            edge_5 = Line(l1_right.get_center(), l2_rl.get_center(), color=GREY_C)
            edge_6 = Line(l1_right.get_center(), l2_rr.get_center(), color=GREY_C)
            edges = VGroup(edge_1, edge_2, edge_3, edge_4, edge_5, edge_6)
            # Assemble Tree
            tree.add(edges, nodes)
            forest_group.add(tree)
            # Define a specific path for the data to travel for this specific tree
            # Tree 0: Left -> Right
            # Tree 1: Right -> Left
            # Tree 2: Left -> Left
            if i == 0:
                path_nodes = [root, l1_left, l2_lr]
            elif i == 1:
                path_nodes = [root, l1_right, l2_rl]
            else:
                path_nodes = [root, l1_left, l2_ll]
            paths.append(path_nodes)
            leaf_nodes.append(path_nodes[-1])
        # Title
        title = Text("Random Forest Classifier", font_size=36, color=BLUE).to_edge(UP)
        subtitle = Text("Ensemble Voting Process", font_size=24, color=GREY).next_to(title, DOWN)
        # 2. Animation Sequence
        # Phase 1: Grow the Forest (0s - 4s)
        # Narration: "At the core, the Random Forest Classifier processes these features."
        self.play(
            Write(title),
            FadeIn(subtitle),
            run_time=1.5
        )
        self.play(
            LaggedStart(
                *[Create(tree) for tree in forest_group],
                lag_ratio=0.3
            ),
            run_time=2.5
        )
        # Phase 2: Data Traversal (4s - 10s)
        # Narration: "The patient's data traverses hundreds of decision trees simultaneously..."
        # Create particles at roots
        particles = VGroup()
        for i in range(3):
            p = Dot(color=YELLOW, radius=0.15).move_to(paths[i][0].get_center())
            # Add a glowing effect
            glow = Dot(color=YELLOW, radius=0.25, fill_opacity=0.3).move_to(p.get_center())
            particle_group = VGroup(glow, p)
            particles.add(particle_group)
        self.play(FadeIn(particles), run_time=1.0)
        # Move particles down the paths
        # Step 1: Root to Level 1
        anims_step_1 = []
        for i in range(3):
            target = paths[i][1].get_center()
            anims_step_1.append(particles[i].animate.move_to(target))
        self.play(*anims_step_1, run_time=1.5, rate_func=linear)
        # Highlight Level 1 decisions (flash the node)
        flash_anims = []
        for i in range(3):
            node = paths[i][1]
            flash_anims.append(Flash(node, color=YELLOW, line_length=0.2, num_lines=4, flash_radius=0.3))
        self.play(*flash_anims, run_time=0.5)
        # Step 2: Level 1 to Leaf (Level 2)
        anims_step_2 = []
        for i in range(3):
            target = paths[i][2].get_center()
            anims_step_2.append(particles[i].animate.move_to(target))
        self.play(*anims_step_2, run_time=1.5, rate_func=linear)
        # Phase 3: Voting (10s - 14.276s)
        # Narration: "...with each tree voting on whether the current pattern matches known complication profiles."
        # Transform leaves to show "Vote"
        vote_anims = []
        vote_texts = VGroup()
        for i, leaf in enumerate(leaf_nodes):
            # Color the leaf based on a mock decision (e.g., Tree 0 & 2 say YES, Tree 1 says NO)
            # Let's make them all agree for visual consistency or vary slightly. 
            # Let's use Teal for "Vote Cast".
            # Animation: Fill the leaf color
            vote_anims.append(leaf.animate.set_fill(TEAL, opacity=1).set_color(TEAL))
            # Create vote text
            v_text = Text("Vote", font_size=16, color=TEAL).next_to(leaf, DOWN, buff=0.2)
            vote_texts.add(v_text)
        self.play(
            *vote_anims,
            run_time=1.0
        )
        self.play(
            Write(vote_texts),
            run_time=1.0
        )
        # Final pulse to indicate consensus
        self.play(
            vote_texts.animate.scale(1.2).set_color(YELLOW),
            particles.animate.scale(1.5).set_opacity(0), # Particles merge into the leaf
            run_time=1.5
        )
        self.wait(1.276) # Pad to reach ~14.276s
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 14.276
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
