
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
        # Create the objects
        # 1. The Forest (View from above: Circles)
        tree_positions = [
            UL * 2 + LEFT,
            UL * 2,
            UP * 2.5,
            UR * 2,
            UR * 2 + RIGHT
        ]
        trees = VGroup()
        for pos in tree_positions:
            # Tree top view: A green circle with a slight variation in shade for "uncorrelated/diverse"
            tree_body = Circle(radius=0.5, color=GREEN, fill_opacity=0.6)
            tree_center = Dot(color=GREEN_E)
            tree_group = VGroup(tree_body, tree_center).move_to(pos)
            trees.add(tree_group)
        # 2. Voting Block
        voting_box = Rectangle(width=3, height=1.5, color=YELLOW, fill_opacity=0.2).move_to(ORIGIN)
        voting_text = Text("Voting", font_size=24, color=YELLOW).move_to(voting_box.get_center())
        voting_group = VGroup(voting_box, voting_text)
        # 3. Connection Lines
        connections = VGroup()
        for tree in trees:
            line = Line(tree.get_bottom(), voting_box.get_top(), color=GREY)
            connections.add(line)
        # 4. Robust Prediction Shield
        # Constructing a shield shape using a polygon
        shield_points = [
            [-0.75, 0.75, 0], # Top Left
            [0.75, 0.75, 0],  # Top Right
            [0.75, 0.0, 0],   # Mid Right
            [0, -1.0, 0],     # Bottom Point
            [-0.75, 0.0, 0]   # Mid Left
        ]
        shield_shape = Polygon(*shield_points, color=BLUE, fill_opacity=0.5).scale(0.8)
        shield_label = Text("Robust\nPrediction", font_size=20, color=WHITE).move_to(shield_shape.get_center())
        shield_group = VGroup(shield_shape, shield_label).move_to(DOWN * 2.5)
        # Output arrow
        output_arrow = Arrow(voting_box.get_bottom(), shield_group.get_top(), color=BLUE, buff=0.1)
        # Animation Sequence
        # Total duration target: ~12.74s
        # Part 1: Show the Forest (Uncorrelated Trees) - approx 3s
        self.play(
            FadeIn(trees, lag_ratio=0.3),
            run_time=3
        )
        self.wait(0.5)
        # Part 2: Connect to Voting Block - approx 3s
        self.play(
            Create(voting_group),
            run_time=1
        )
        self.play(
            Create(connections, lag_ratio=0.1),
            run_time=2
        )
        # Part 3: Processing (Highlighting diversity) - approx 2s
        # Pulse the voting box to show processing
        self.play(
            voting_box.animate.set_fill(opacity=0.5),
            run_time=0.5
        )
        self.play(
            voting_box.animate.set_fill(opacity=0.2),
            run_time=0.5
        )
        self.wait(1)
        # Part 4: Output the Result - approx 3.5s
        self.play(
            GrowArrow(output_arrow),
            run_time=1
        )
        self.play(
            FadeIn(shield_group, shift=UP),
            shield_shape.animate.set_fill(opacity=0.8),
            run_time=2
        )
        # Final hold to reach ~12.74s
        self.wait(1.24)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 12.74
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
