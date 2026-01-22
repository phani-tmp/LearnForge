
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
        # Create the timeline at the bottom
        timeline = NumberLine(
            x_range=[8, 0, -1],
            length=10,
            color=GREY,
            include_numbers=True,
            label_direction=DOWN,
            font_size=24
        ).to_edge(DOWN, buff=1)
        timeline_label = Text("Million Years Ago", font_size=24, color=GREY).next_to(timeline, DOWN, buff=0.5)
        # Highlight range for divergence (6-8 MYA)
        # On this number line: 8 is left, 0 is right. 
        # 6-8 is the segment from x_value 8 to x_value 6.
        highlight_line = Line(
            timeline.n2p(8),
            timeline.n2p(6),
            color=YELLOW,
            stroke_width=6
        )
        divergence_text = Text("Divergence\n6-8 MYA", font_size=24, color=YELLOW).next_to(highlight_line, UP)
        # Phylogenetic Tree Construction
        # Ancestor line coming from left off-screen to the time of split (approx 7 MYA)
        split_point = timeline.n2p(7) + UP * 2 # Lifted up from timeline
        ancestor_start = split_point + LEFT * 4
        ancestor_line = Line(ancestor_start, split_point, color=GREY, stroke_width=4)
        # The branches
        # Chimp/Other lineage (fades to background/grey)
        other_branch = Line(split_point, split_point + UR * 1.5, color=GREY_C, stroke_width=2)
        # Human lineage (extends forward in time towards 0 MYA)
        human_end = timeline.n2p(0) + UP * 2
        human_branch = Line(split_point, human_end, color=BLUE, stroke_width=6)
        human_label = Text("Hominin Lineage", font_size=24, color=BLUE).next_to(human_branch, UP, buff=0.2)
        # Traits Icons
        # 1. Bipedalism (Geometric Legs)
        leg_center = human_branch.point_from_proportion(0.3) + UP * 0.5
        leg_l = Line(leg_center + UP*0.3, leg_center + DL*0.3, color=WHITE, stroke_width=4)
        leg_r = Line(leg_center + UP*0.3, leg_center + DR*0.3, color=WHITE, stroke_width=4)
        legs_icon = VGroup(leg_l, leg_r)
        bipedal_text = Text("Upright Walking", font_size=20, color=WHITE).next_to(legs_icon, UP)
        # 2. Brain (Glowing Circle)
        brain_center = human_branch.point_from_proportion(0.8) + UP * 0.5
        brain_shape = Circle(radius=0.2, color=BLUE_E, fill_opacity=0.8, fill_color=BLUE)
        # To show "Larger", we will scale it up
        brain_glow = Circle(radius=0.4, color=YELLOW, stroke_opacity=0.5).move_to(brain_center)
        brain_text = Text("Larger Brain", font_size=20, color=BLUE).next_to(brain_glow, UP)
        brain_group = VGroup(brain_shape, brain_glow)
        # --- ANIMATION SEQUENCE (Total ~13.8s) ---
        # 1. Timeline Setup (2s)
        self.play(
            Create(timeline),
            Write(timeline_label),
            run_time=2
        )
        # 2. Divergence Logic (3.5s)
        self.play(
            Create(ancestor_line),
            run_time=1.5
        )
        self.play(
            Create(highlight_line),
            FadeIn(divergence_text, shift=DOWN),
            run_time=1
        )
        self.play(
            Create(other_branch),
            Create(human_branch),
            Write(human_label),
            run_time=1
        )
        # 3. Bipedalism Trait (4s)
        # "Since that split... upright walking"
        self.play(
            FadeIn(legs_icon, shift=UP),
            Write(bipedal_text),
            run_time=1.5
        )
        # Animate legs walking slightly
        self.play(
            Rotate(leg_l, angle=0.2, about_point=leg_center+UP*0.3),
            Rotate(leg_r, angle=-0.2, about_point=leg_center+UP*0.3),
            run_time=0.5
        )
        self.play(
            Rotate(leg_l, angle=-0.4, about_point=leg_center+UP*0.3),
            Rotate(leg_r, angle=0.4, about_point=leg_center+UP*0.3),
            run_time=0.5
        )
        self.play(
            Rotate(leg_l, angle=0.2, about_point=leg_center+UP*0.3),
            Rotate(leg_r, angle=-0.2, about_point=leg_center+UP*0.3),
            run_time=0.5
        )
        self.wait(1)
        # 4. Brain Trait (4.3s)
        # "...significantly larger, more complex brains."
        self.play(
            FadeIn(brain_shape, shift=UP),
            run_time=1
        )
        self.play(
            brain_shape.animate.scale(1.5),
            FadeIn(brain_glow),
            Write(brain_text),
            run_time=2
        )
        self.play(
            Indicate(brain_shape, color=YELLOW),
            run_time=1.3
        )
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 13.868
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
