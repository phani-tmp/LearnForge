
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

class MyScene(MovingCameraScene):
    def construct(self):
        # NO HEADER - Handled by UI
        
        # Main Content
        # Create text labels for the species
        chimp_text = Text("Modern Chimp", font_size=28, color=TEAL)
        human_text = Text("Modern Human", font_size=28, color=BLUE)
        # Initial positioning for the misconception (Side by side)
        chimp_text.move_to(LEFT * 3)
        human_text.move_to(RIGHT * 3)
        # 1. Show the misconception
        self.play(
            Write(chimp_text),
            Write(human_text),
            run_time=1.5
        )
        # Draw arrow representing direct evolution (The mistake)
        direct_arrow = Arrow(start=chimp_text.get_right(), end=human_text.get_left(), buff=0.3, color=GREY)
        self.play(Create(direct_arrow), run_time=1.0)
        # Create a big Red X
        line_1 = Line(start=UL, end=DR).set_color(RED).scale(0.5)
        line_2 = Line(start=UR, end=DL).set_color(RED).scale(0.5)
        red_x = VGroup(line_1, line_2).move_to(direct_arrow.get_center())
        self.play(Create(red_x), run_time=0.5)
        self.wait(2.0) # Narrator: "common mistake..."
        # 2. Transition to the correct model (The 'Y' Tree)
        # Define target positions for the labels (Top of the Y)
        chimp_target_pos = UP * 1.5 + LEFT * 2.5
        human_target_pos = UP * 1.5 + RIGHT * 2.5
        # Define the root of the tree
        root_point = DOWN * 2.0
        ancestor_dot = Dot(point=root_point, color=YELLOW, radius=0.15)
        # Define the branches connecting root to targets
        branch_left = Line(start=root_point, end=chimp_target_pos + DOWN * 0.3, color=WHITE)
        branch_right = Line(start=root_point, end=human_target_pos + DOWN * 0.3, color=WHITE)
        tree_branches = VGroup(branch_left, branch_right)
        # Fade out the mistake
        self.play(
            FadeOut(direct_arrow),
            FadeOut(red_x),
            run_time=1.0
        )
        # Move labels to new positions and draw the tree simultaneously
        self.play(
            chimp_text.animate.move_to(chimp_target_pos),
            human_text.animate.move_to(human_target_pos),
            Create(tree_branches),
            run_time=2.0
        )
        # 3. Highlight the Common Ancestor
        ancestor_label = Text("Common Ancestor", font_size=24, color=YELLOW)
        ancestor_label.next_to(ancestor_dot, DOWN, buff=0.2)
        time_label = Text("Millions of years ago", font_size=18, color=GREY)
        time_label.next_to(ancestor_label, DOWN, buff=0.1)
        # Animate the dot appearing with a glow effect
        self.play(
            FadeIn(ancestor_dot, scale=0.5),
            Write(ancestor_label),
            run_time=1.5
        )
        # Emphasize the divergence point
        self.play(
            Indicate(ancestor_dot, scale_factor=2.0, color=YELLOW),
            FadeIn(time_label),
            run_time=1.5
        )
        # Final hold for narration
        self.wait(2.0)
        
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
