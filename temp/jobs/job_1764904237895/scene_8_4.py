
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
        # Scene: SLO 8: The Mechanism of Ensemble Learning and Decision Trees - Part 4
        # Focus: The voting mechanism in a Random Forest for patient prognosis.
        # 1. Setup Patient (Left) and Forest (Right).
        # 2. Draw lines from Patient to Trees (Broadcasting input).
        # 3. Generate 'Vote' tickets (Red for Sepsis, Green for Safe).
        # 4. Animate tickets flying to central piles (Voting accumulation).
        # Patient Representation
        patient_head = Circle(radius=0.3, color=WHITE, fill_opacity=1)
        patient_body = RoundedRectangle(corner_radius=0.2, height=0.8, width=0.6, color=WHITE, fill_opacity=1)
        patient_body.next_to(patient_head, DOWN, buff=0)
        patient = VGroup(patient_head, patient_body).move_to(LEFT * 4.5)
        patient_label = Text("Patient", font_size=20).next_to(patient, DOWN)
        # Forest Representation (Ensemble)
        trees = VGroup()
        # Staggered positions for a natural forest look on the right side
        tree_positions = [
            RIGHT * 3 + UP * 2.5,
            RIGHT * 5 + UP * 1.5,
            RIGHT * 3 + UP * 0.5,
            RIGHT * 5 + DOWN * 0.5,
            RIGHT * 3 + DOWN * 1.5,
        ]
        for pos in tree_positions:
            trunk = Rectangle(width=0.25, height=0.5, color=GREY, fill_opacity=1)
            # Using Triangle for tree foliage
            foliage = Triangle(color=GREEN, fill_opacity=1).scale(0.7)
            foliage.next_to(trunk, UP, buff=0)
            tree = VGroup(trunk, foliage).move_to(pos)
            trees.add(tree)
        forest_label = Text("Random Forest", font_size=24).next_to(trees, UP)
        # Animation Phase 1: Intro (2s)
        self.play(
            FadeIn(patient, shift=RIGHT),
            Write(patient_label),
            FadeIn(trees, shift=LEFT),
            Write(forest_label),
            run_time=2.0
        )
        # Animation Phase 2: Input Distribution (2s)
        # Lines connecting patient to every tree
        connections = VGroup()
        for tree in trees:
            line = Line(start=patient.get_right(), end=tree.get_left(), color=BLUE, stroke_opacity=0.6)
            connections.add(line)
        self.play(
            Create(connections, lag_ratio=0.1),
            run_time=2.0
        )
        # Animation Phase 3: Voting Tickets Generation (1s)
        votes = VGroup()
        # Simulation: Trees 0, 2, 3 predict Sepsis (Red), Trees 1, 4 predict Safe (Green)
        vote_colors = [RED, GREEN, RED, RED, GREEN]
        vote_texts = ["!", "✓", "!", "!", "✓"]
        for i, tree in enumerate(trees):
            # Ticket shape
            ticket_bg = Rectangle(width=0.5, height=0.3, color=vote_colors[i], fill_opacity=1)
            ticket_sym = Text(vote_texts[i], font_size=16, color=WHITE).move_to(ticket_bg.get_center())
            ticket = VGroup(ticket_bg, ticket_sym).move_to(tree.get_center())
            votes.add(ticket)
        self.play(
            FadeIn(votes, scale=0.5),
            run_time=1.0
        )
        # Animation Phase 4: Voting Process / Aggregation (3.5s)
        # Tickets fly to two piles in the center: Red (Sepsis) vs Green (Safe)
        red_pile_pos = LEFT * 1
        green_pile_pos = RIGHT * 1
        red_count = 0
        green_count = 0
        vote_anims = []
        for i, vote in enumerate(votes):
            if vote_colors[i] == RED:
                # Stack upwards
                target = red_pile_pos + UP * (red_count * 0.4)
                red_count += 1
            else:
                target = green_pile_pos + UP * (green_count * 0.4)
                green_count += 1
            # Path arc for smoother visual
            vote_anims.append(vote.animate.move_to(target))
        title_text = Text("Voting Process", font_size=36, color=YELLOW).to_edge(UP)
        sepsis_label = Text("Complication", font_size=16, color=RED).next_to(red_pile_pos, DOWN, buff=1.5)
        safe_label = Text("Safe", font_size=16, color=GREEN).next_to(green_pile_pos, DOWN, buff=1.5)
        self.play(
            *vote_anims,
            FadeOut(connections), # Remove lines to focus on votes
            Write(title_text),
            FadeIn(sepsis_label),
            FadeIn(safe_label),
            run_time=3.5
        )
        # Hold for final narration (approx 1.84s remaining)
        self.wait(1.84)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 10.34
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
