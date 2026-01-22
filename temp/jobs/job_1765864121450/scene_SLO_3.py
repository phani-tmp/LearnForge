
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
        # Scene: SL0 1: Introduction to Chemical Stability and Noble Gases - Part 3
        # Narration: "For most elements, stability is achieved through the Octet Rule. This rule states that atoms are most stable when they possess eight electrons in that outer valence shell."
        # Setup the atom geometry
        nucleus = Circle(radius=0.6, color=RED, fill_opacity=0.8, fill_color=RED_E)
        nucleus_text = Text("?", font_size=24, color=WHITE).move_to(nucleus.get_center())
        shell = Circle(radius=2.2, color=WHITE, stroke_opacity=0.5)
        # Calculate electron positions (8 evenly spaced)
        # Angles: 0, 45, 90, 135, 180, 225, 270, 315
        radius = 2.2
        electrons = VGroup()
        empty_slots = VGroup()
        fill_electrons = VGroup()
        # Create 6 existing electrons (Indices 0 to 5)
        for i in range(6):
            angle = i * (2 * np.pi / 8)
            pos = np.array([radius * np.cos(angle), radius * np.sin(angle), 0])
            e = Circle(radius=0.15, color=BLUE, fill_opacity=1, fill_color=BLUE_A)
            e.move_to(pos)
            electrons.add(e)
        # Create 2 empty slots (Indices 6 and 7)
        for i in range(6, 8):
            angle = i * (2 * np.pi / 8)
            pos = np.array([radius * np.cos(angle), radius * np.sin(angle), 0])
            # Visual placeholder for empty slot
            slot = DashedVMobject(Circle(radius=0.15, color=GREY), num_dashes=6)
            slot.move_to(pos)
            empty_slots.add(slot)
            # The electron that will eventually fill it
            fill_e = Circle(radius=0.15, color=GREEN, fill_opacity=1, fill_color=GREEN_A)
            fill_e.move_to(pos)
            fill_electrons.add(fill_e)
        atom_group = VGroup(nucleus, nucleus_text, shell, electrons, empty_slots)
        atom_group.move_to(DOWN * 0.5)
        # Text elements
        title_text = Text("The Octet Rule", font_size=40, color=YELLOW).to_edge(UP)
        stability_text = Text("Goal: 8 Electrons", font_size=32, color=BLUE).next_to(atom_group, UP)
        target_number = Text("8", font_size=48, color=WHITE).move_to(nucleus.get_center())
        # Animation Sequence
        # ------------------
        # 0.0s - 3.0s: "For most elements, stability is achieved through the Octet Rule."
        self.play(
            FadeIn(atom_group),
            Write(title_text),
            run_time=2.0
        )
        # Shake the atom to show instability (6 electrons is not stable)
        self.play(
            Wiggle(atom_group, scale_value=1.05, rotation_angle=0.03 * TAU, n_wiggles=4),
            run_time=1.0
        )
        # 3.0s - 7.0s: "This rule states that atoms are most stable..."
        # Highlight the empty slots
        self.play(
            empty_slots.animate.scale(1.5).set_color(YELLOW),
            run_time=1.0
        )
        self.play(
            empty_slots.animate.scale(1/1.5).set_color(GREY),
            run_time=1.0
        )
        # Show the text "Goal: 8 Electrons"
        self.play(
            FadeIn(stability_text),
            run_time=1.5
        )
        self.wait(0.5)
        # 7.0s - 10.532s: "...when they possess eight electrons in that outer valence shell."
        # Transform the nucleus text "?" to "8"
        self.play(
            ReplacementTransform(nucleus_text, target_number),
            nucleus.animate.set_color(GREEN).set_fill(GREEN_E), # Turn nucleus green for stability
            run_time=1.0
        )
        # Fill the empty slots to complete the octet
        self.play(
            ReplacementTransform(empty_slots, fill_electrons),
            run_time=1.0
        )
        # Turn the shell and original electrons green to signify stability achieved
        self.play(
            shell.animate.set_color(GREEN),
            electrons.animate.set_color(GREEN).set_fill(GREEN_A),
            Flash(nucleus, color=WHITE, line_length=0.5), # Emphasis
            run_time=1.5
        )
        self.wait(0.032) # Pad to exact timing
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 10.532
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
