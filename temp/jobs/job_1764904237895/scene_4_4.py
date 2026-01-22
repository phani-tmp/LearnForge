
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
        # 1. SETUP OBJECTS
        # --- The Random Forest Model (Visualized as 3 Decision Trees) ---
        # Helper to create a single tree graphic
        def create_tree(color=BLUE):
            root = Circle(radius=0.15, color=WHITE, fill_color=color, fill_opacity=1)
            # Branches
            l_line = Line(root.get_bottom(), root.get_bottom() + DL * 0.8, color=GREY_B)
            r_line = Line(root.get_bottom(), root.get_bottom() + DR * 0.8, color=GREY_B)
            # Leaf Nodes
            l_node = Circle(radius=0.1, color=WHITE, fill_color=color, fill_opacity=0.8).move_to(l_line.get_end())
            r_node = Circle(radius=0.1, color=WHITE, fill_color=color, fill_opacity=0.8).move_to(r_line.get_end())
            return VGroup(l_line, r_line, root, l_node, r_node)
        tree1 = create_tree(GREEN).move_to(RIGHT * 2 + UP * 1.5)
        tree2 = create_tree(GREEN_D).move_to(RIGHT * 1 + DOWN * 0.5)
        tree3 = create_tree(TEAL).move_to(RIGHT * 3 + DOWN * 0.5)
        # Connecting lines to suggest an ensemble model
        connector1 = Line(tree1[2].get_bottom(), tree2[2].get_top(), color=GREY_A, stroke_width=2)
        connector2 = Line(tree1[2].get_bottom(), tree3[2].get_top(), color=GREY_A, stroke_width=2)
        forest_group = VGroup(connector1, connector2, tree1, tree2, tree3)
        forest_label = Text("Random Forest Classifier", font_size=24, color=WHITE).next_to(forest_group, UP)
        # --- Historical Data Blocks ---
        # A grid of small squares representing patient records
        data_blocks = VGroup(*[
            Square(side_length=0.15, fill_color=BLUE_B, fill_opacity=0.9, color=BLUE_D)
            for _ in range(20)
        ])
        data_blocks.arrange_in_grid(rows=4, cols=5, buff=0.1)
        data_blocks.move_to(LEFT * 4)
        data_label = Text("NSQIP Data (2014-2020)", font_size=24, color=BLUE_B).next_to(data_blocks, UP)
        # --- Outcomes (Warnings) ---
        # Warning signs for the complications
        def create_warning(text_str, color):
            # Triangle shape
            triangle = Triangle(color=color, fill_opacity=0.2).scale(0.3)
            exclam = Text("!", color=color, font_size=36).move_to(triangle.get_center())
            label = Text(text_str, color=color, font_size=20).next_to(triangle, RIGHT)
            return VGroup(triangle, exclam, label)
        sepsis_warn = create_warning("Sepsis", RED)
        wound_warn = create_warning("Wound Infection", ORANGE)
        # Position warnings near the trees
        sepsis_warn.next_to(tree2, DOWN, buff=0.5)
        wound_warn.next_to(tree3, DOWN, buff=0.5)
        # 2. ANIMATION SEQUENCE (approx 11.5 seconds)
        # Scene Start: Show Data and Model Structure (2s)
        self.play(
            FadeIn(data_blocks, shift=RIGHT),
            Write(data_label),
            Create(forest_group),
            Write(forest_label),
            run_time=2.0
        )
        # Action: Data flows into the model (Training phase) (4s)
        # We create copies of blocks that fly into the trees
        # Create a stream of blocks
        stream_blocks = data_blocks.copy()
        # Animation: Move blocks to forest center and fade out (absorbing)
        self.play(
            stream_blocks.animate.arrange(RIGHT, buff=0.05).move_to(ORIGIN).scale(0.5),
            run_time=1.0
        )
        self.play(
            MoveAlongPath(stream_blocks, Line(ORIGIN, forest_group.get_center())),
            run_time=1.5,
            rate_func=linear
        )
        # Flash the trees to symbolize learning as data hits them
        self.play(
            FadeOut(stream_blocks),
            forest_group.animate.set_color(YELLOW).set_color(WHITE), # Flash effect
            Wiggle(tree1, scale_value=1.2, rotation_angle=0.05 * PI),
            Wiggle(tree2, scale_value=1.2, rotation_angle=0.05 * PI),
            Wiggle(tree3, scale_value=1.2, rotation_angle=0.05 * PI),
            run_time=1.5
        )
        # Result: Show the outcomes being learned (3s)
        # Pop up the warning signs
        self.play(
            GrowFromCenter(sepsis_warn),
            GrowFromCenter(wound_warn),
            run_time=1.5
        )
        # Emphasize the connection
        lines_to_outcomes = VGroup(
            DashedLine(tree2.get_bottom(), sepsis_warn.get_top(), color=RED),
            DashedLine(tree3.get_bottom(), wound_warn.get_top(), color=ORANGE)
        )
        self.play(
            Create(lines_to_outcomes),
            sepsis_warn.animate.scale(1.1),
            wound_warn.animate.scale(1.1),
            run_time=1.5
        )
        # Hold for narration to finish (2.5s)
        self.wait(2.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 11.492
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
