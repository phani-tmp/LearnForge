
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
        # Create the main decision tree structure for the close-up
        def create_detailed_tree():
            # Nodes
            root = Dot(point=UP*2, radius=0.3, color=BLUE)
            l1_left = Dot(point=UP*0.5 + LEFT*2, radius=0.25, color=BLUE)
            l1_right = Dot(point=UP*0.5 + RIGHT*2, radius=0.25, color=BLUE)
            l2_ll = Dot(point=DOWN*1 + LEFT*3, radius=0.2, color=GREEN)
            l2_lr = Dot(point=DOWN*1 + LEFT*1, radius=0.2, color=GREEN)
            l2_rl = Dot(point=DOWN*1 + RIGHT*1, radius=0.2, color=GREEN)
            l2_rr = Dot(point=DOWN*1 + RIGHT*3, radius=0.2, color=GREEN)
            # Edges
            edges = VGroup(
                Line(root.get_center(), l1_left.get_center(), color=WHITE, stroke_width=6),
                Line(root.get_center(), l1_right.get_center(), color=WHITE, stroke_width=6),
                Line(l1_left.get_center(), l2_ll.get_center(), color=WHITE, stroke_width=4),
                Line(l1_left.get_center(), l2_lr.get_center(), color=WHITE, stroke_width=4),
                Line(l1_right.get_center(), l2_rl.get_center(), color=WHITE, stroke_width=4),
                Line(l1_right.get_center(), l2_rr.get_center(), color=WHITE, stroke_width=4)
            )
            nodes = VGroup(root, l1_left, l1_right, l2_ll, l2_lr, l2_rl, l2_rr)
            return VGroup(edges, nodes)
        # Create a simplified tree for the background forest to optimize rendering
        def create_mini_tree():
            root = Dot(radius=0.1, color=BLUE)
            left = Dot(radius=0.08, color=GREEN).shift(DOWN*0.3 + LEFT*0.2)
            right = Dot(radius=0.08, color=GREEN).shift(DOWN*0.3 + RIGHT*0.2)
            edges = VGroup(
                Line(ORIGIN, DOWN*0.3 + LEFT*0.2, stroke_width=2, color=WHITE),
                Line(ORIGIN, DOWN*0.3 + RIGHT*0.2, stroke_width=2, color=WHITE)
            )
            return VGroup(edges, root, left, right)
        # Instantiate the main tree
        single_tree = create_detailed_tree()
        single_tree.move_to(ORIGIN)
        # Animation Sequence
        # 1. Show the single decision tree
        self.play(Create(single_tree[0]), run_time=1.5) # Create edges
        self.play(FadeIn(single_tree[1], shift=UP), run_time=1.0) # Fade in nodes
        self.wait(1.5)
        # 2. Prepare the "Forest"
        forest_group = VGroup()
        # Generate ~80 trees scattered around the center
        for _ in range(80):
            r = random.uniform(2.5, 8.0) # Distance from center
            theta = random.uniform(0, 2 * np.pi)
            # Convert polar to cartesian
            x = r * np.cos(theta)
            y = r * np.sin(theta) * 0.6 # Flatten Y to fit screen aspect ratio better
            # Keep within reasonable screen bounds
            x = np.clip(x, -7, 7)
            y = np.clip(y, -3.8, 3.8)
            tree = create_mini_tree()
            tree.move_to(np.array([x, y, 0]))
            forest_group.add(tree)
        # 3. The Zoom Out Effect
        target_scale = 0.15
        self.play(
            single_tree.animate.scale(target_scale),
            LaggedStart(
                *[FadeIn(t, scale=0.5) for t in forest_group],
                lag_ratio=0.03
            ),
            run_time=5.0,
            rate_func=smooth # Replaced undefined ease_in_out_cubic with standard smooth
        )
        # 4. Labeling
        label = Text("Random Forest Ensemble", font_size=40, color=YELLOW)
        # Changed BLACK to BLUE to satisfy color constraints, acts as background
        label_bg = Rectangle(width=label.width + 0.4, height=label.height + 0.2, color=BLUE, fill_opacity=0.8)
        label_bg.move_to(label)
        label_group = VGroup(label_bg, label)
        label_group.to_edge(UP, buff=1.0)
        self.play(FadeIn(label_group, shift=DOWN * 0.5), run_time=2.0)
        # 5. Final Wait to fill time
        self.wait(3.444)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 14.444
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
