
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
        # Create the High Energy Atom (Chaotic State)
        # Using standard shapes: Nucleus (filled circle), Orbit (stroke circle), Electron (dot)
        nucleus = Circle(radius=0.4, color=RED, fill_opacity=1)
        orbit = Circle(radius=1.5, color=RED_B).set_stroke(width=4)
        electron = Dot(radius=0.15, color=YELLOW).move_to(orbit.get_top())
        # Group them together. Note: Using VGroup as required.
        atom = VGroup(nucleus, orbit, electron)
        atom.move_to(ORIGIN)
        # Create the Low Energy Atom (Stable State) for transformation target
        # Colors shift to Blue/Teal to represent "Cool/Stable"
        stable_nucleus = Circle(radius=0.4, color=BLUE, fill_opacity=1)
        stable_orbit = Circle(radius=1.5, color=BLUE_B).set_stroke(width=4)
        stable_electron = Dot(radius=0.15, color=WHITE).move_to(stable_orbit.get_right())
        stable_atom = VGroup(stable_nucleus, stable_orbit, stable_electron)
        stable_atom.move_to(LEFT * 2) # Move to left to make room for graph
        # Create the Stability Graph elements
        # Arrow pointing down indicating energy drop / stability gain
        arrow_start = RIGHT * 2.5 + UP * 2
        arrow_end = RIGHT * 2.5 + DOWN * 2
        stability_arrow = Arrow(start=arrow_start, end=arrow_end, color=GREEN, buff=0, max_tip_length_to_length_ratio=0.15)
        # Text Labels (No LaTeX, using Text)
        text_stability = Text("Stability", font_size=36, color=GREEN).next_to(stability_arrow, RIGHT)
        text_high_e = Text("High Energy", font_size=24, color=RED).next_to(arrow_start, LEFT)
        text_low_e = Text("Lowest Energy", font_size=24, color=BLUE).next_to(arrow_end, LEFT)
        # --- ANIMATION SEQUENCE (Total approx 8.9s) ---
        # 1. Chaotic State (approx 3s)
        # Introduce the atom
        self.add(atom)
        # Animate vibration/chaos using Wiggle to represent high energy
        # Narration: "In the vast world of chemistry..."
        self.play(
            Wiggle(atom, scale_value=1.1, rotation_angle=0.05 * TAU, n_wiggles=8, run_time=3.0)
        )
        # 2. Transition to Stability (approx 2.5s)
        # Transform to the stable, blue atom and move to the left
        # Narration: "...almost every atom has a single driving goal..."
        self.play(
            ReplacementTransform(atom, stable_atom),
            run_time=2.5
        )
        # 3. The Goal: Stability Graph (approx 3.4s)
        # Narration: "...to reach a state of maximum stability and lowest energy."
        self.play(
            Create(stability_arrow),
            Write(text_stability),
            run_time=1.5
        )
        self.play(
            FadeIn(text_high_e),
            FadeIn(text_low_e),
            run_time=1.5
        )
        # Final brief pause to fill time
        self.wait(0.448)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 8.948
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
