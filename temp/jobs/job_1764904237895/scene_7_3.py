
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
        # Setup the scene elements
        # 1. Create the Forest (Top of screen)
        trees = VGroup()
        for i in range(7):
            # Stylized tree: Triangle top, small rect trunk
            trunk = Rectangle(width=0.15, height=0.4, color=GREY, fill_opacity=1)
            leaves = Triangle(color=GREEN, fill_opacity=1).scale(0.6).next_to(trunk, UP, buff=0)
            tree = VGroup(trunk, leaves)
            trees.add(tree)
        trees.arrange(RIGHT, buff=0.8).to_edge(UP, buff=1)
        # 2. Create Patient Profile (Enters from Left)
        profile_rect = Rectangle(width=1.2, height=1.5, color=BLUE, fill_opacity=0.2)
        profile_lines = VGroup(*[
            Line(start=LEFT*0.4, end=RIGHT*0.4, color=WHITE).shift(UP*0.3 - i*0.2)
            for i in range(4)
        ])
        profile_text = Text("Patient", font_size=16).next_to(profile_rect, DOWN)
        patient_profile = VGroup(profile_rect, profile_lines, profile_text).move_to(LEFT * 6)
        # 3. Create Tally Board (Bottom Center)
        tally_base = Line(start=LEFT*2, end=RIGHT*2, color=WHITE).shift(DOWN * 2)
        sepsis_label = Text("Sepsis", color=RED, font_size=20).next_to(tally_base, DOWN).shift(LEFT)
        healthy_label = Text("Healthy", color=GREEN, font_size=20).next_to(tally_base, DOWN).shift(RIGHT)
        tally_group = VGroup(tally_base, sepsis_label, healthy_label)
        # Animation Sequence starts here
        # Phase 1: Patient Entry (2s)
        self.play(
            FadeIn(trees, shift=DOWN),
            patient_profile.animate.move_to(LEFT * 4),
            run_time=2
        )
        # Phase 2: Analysis/Broadcasting (3s)
        # "When it is time to make a prediction..."
        # Create small copies of data flying to trees
        data_packets = VGroup()
        for tree in trees:
            packet = profile_rect.copy().scale(0.15).set_color(YELLOW).move_to(patient_profile)
            data_packets.add(packet)
        self.play(
            LaggedStart(*[
                packet.animate.move_to(tree.get_center()) 
                for packet in data_packets
            ], lag_ratio=0.1),
            run_time=2
        )
        self.play(FadeOut(data_packets), run_time=0.5)
        # Phase 3: Voting (3s)
        # "...every single tree casts a vote..."
        # Define votes: 5 Red (Sepsis), 2 Green (Healthy)
        votes = VGroup()
        vote_colors = [RED, RED, GREEN, RED, RED, GREEN, RED] # Majority Red
        vote_targets = [] # Will calculate where they land on the tally board
        sepsis_count = 0
        healthy_count = 0
        for i, tree in enumerate(trees):
            color = vote_colors[i]
            dot = Circle(radius=0.15, color=color, fill_opacity=1).move_to(tree.get_center())
            votes.add(dot)
            # Determine target position (stacking dots)
            if color == RED:
                target = tally_base.get_center() + LEFT + UP * (0.3 * sepsis_count + 0.2)
                sepsis_count += 1
            else:
                target = tally_base.get_center() + RIGHT + UP * (0.3 * healthy_count + 0.2)
                healthy_count += 1
            vote_targets.append(target)
        self.play(Create(tally_group), run_time=1)
        # Trees flash their decision color
        self.play(
            LaggedStart(*[
                Flash(tree, color=vote_colors[i], flash_radius=0.5, line_length=0.2)
                for i, tree in enumerate(trees)
            ], lag_ratio=0.1),
            run_time=1.5
        )
        # Phase 4: Tallying (3s)
        # "...algorithm selects the outcome chosen by the majority."
        # Move dots to the tally board
        animations = []
        for i, dot in enumerate(votes):
            animations.append(dot.animate.move_to(vote_targets[i]))
        self.play(
            FadeIn(votes, run_time=0.1), # Make sure they are visible before moving
            LaggedStart(*animations, lag_ratio=0.1),
            run_time=2.5
        )
        # Phase 5: Majority Declaration (2.58s)
        # Draw a box around the winner
        winner_box = Rectangle(width=1.5, height=2.0, color=YELLOW).move_to(tally_base.get_center() + LEFT + UP*0.8)
        majority_text = Text("Majority Vote", color=YELLOW, font_size=24).next_to(winner_box, UP)
        self.play(
            Create(winner_box),
            Write(majority_text),
            run_time=1.5
        )
        self.wait(1.08)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 13.58
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
