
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
        # Define the components of the Bohr model (using Neon as an example: 2 inner, 8 outer)
        # 1. Nucleus
        nucleus = Circle(radius=0.3, color=RED, fill_opacity=1)
        nucleus_text = Text("Ne", font_size=24, color=WHITE).move_to(nucleus)
        nucleus_group = VGroup(nucleus, nucleus_text)
        # 2. Electron Shells (Orbits)
        # Inner shell
        r_inner = 1.0
        orbit_inner = Circle(radius=r_inner, color=WHITE, stroke_width=2)
        # Outer shell (Valence)
        r_outer = 2.0
        orbit_outer = Circle(radius=r_outer, color=WHITE, stroke_width=2)
        # 3. Electrons
        # Inner electrons (2)
        electrons_inner = VGroup()
        for i in range(2):
            angle = i * PI + PI / 2  # Top and bottom
            pos = orbit_inner.point_at_angle(angle)
            electron = Circle(radius=0.1, color=BLUE, fill_opacity=1).move_to(pos)
            electrons_inner.add(electron)
        # Outer electrons (8) - Valence
        electrons_outer = VGroup()
        for i in range(8):
            angle = i * (2 * PI / 8)
            pos = orbit_outer.point_at_angle(angle)
            electron = Circle(radius=0.1, color=BLUE, fill_opacity=1).move_to(pos)
            electrons_outer.add(electron)
        # Group everything together
        atom = VGroup(orbit_inner, orbit_outer, nucleus_group, electrons_inner, electrons_outer)
        atom.move_to(ORIGIN)
        # ---------------------------------------------------------------------
        # ANIMATION SEQUENCE (approx 11 seconds)
        # ---------------------------------------------------------------------
        # 0s - 2s: Introduce the atom
        # Start slightly small to enhance the zoom effect later
        atom.scale(0.8)
        self.play(FadeIn(atom), run_time=2)
        # 2s - 5s: Zoom into the atom
        # Narration: "This stability is largely determined by valence electrons."
        # We simulate a camera zoom by scaling the VGroup up significantly
        self.play(
            atom.animate.scale(2.5),
            run_time=3
        )
        # 5s - 8s: Highlight Valence Shell, Dim Core
        # Narration: "These are the electrons orbiting in the outermost shell..."
        # Highlight outer components (Yellow) and dim inner components
        self.play(
            # Highlight Outer
            orbit_outer.animate.set_color(YELLOW).set_stroke(width=6),
            electrons_outer.animate.set_color(YELLOW).scale(1.2),
            # Dim Inner
            orbit_inner.animate.set_stroke(opacity=0.2),
            electrons_inner.animate.set_fill(opacity=0.2),
            nucleus_group.animate.set_opacity(0.2),
            run_time=3
        )
        # 8s - 11s: Label and Interface Concept
        # Narration: "...acting as the atom's interface with the rest of the universe."
        label = Text("Valence Shell", font_size=36, color=YELLOW)
        label.next_to(orbit_outer, UP, buff=0.2)
        # Create label and gently pulse the valence electrons to emphasize "interface"
        self.play(Write(label), run_time=1.5)
        self.play(
            electrons_outer.animate.scale(1.1),
            rate_func=there_and_back,
            run_time=1.5
        )
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 11.012
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
