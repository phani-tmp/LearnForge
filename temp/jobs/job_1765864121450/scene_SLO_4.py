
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
        # Create a grid representation of the Periodic Table
        # We will construct a simplified block layout to focus on Group 18
        rows = 7
        cols = 18
        square_size = 0.35
        spacing = 0.05
        ptable_group = VGroup()
        group_18 = VGroup()
        ne_square = VGroup()
        ar_square = VGroup()
        # Construct the table visual
        for r in range(rows):
            for c in range(cols):
                # Determine position
                x_pos = (c - (cols / 2)) * (square_size + spacing)
                y_pos = ((rows / 2) - r) * (square_size + spacing)
                # Create element box
                sq = Square(side_length=square_size)
                sq.set_fill(GREY, opacity=0.3)
                sq.set_stroke(WHITE, width=1)
                sq.move_to([x_pos, y_pos, 0])
                # Logic for Group 18 (Noble Gases) - Column 17 index (18th col)
                if c == 17:
                    sq.set_fill(TEAL, opacity=0.8)
                    group_18.add(sq)
                    # Identify Neon (Row 2 -> index 1) and Argon (Row 3 -> index 2)
                    if r == 1:
                        ne_square = sq
                    elif r == 2:
                        ar_square = sq
                # Simple logic to hide non-existent elements in top rows for shape accuracy
                # Row 1 only has col 0 and 17. Row 2/3 skip middle block.
                # This is a rough approximation for visual clarity
                should_add = True
                if r == 0 and (0 < c < 17): should_add = False
                if (1 <= r <= 2) and (1 < c < 12): should_add = False
                if should_add:
                    ptable_group.add(sq)
        # Center the table
        ptable_group.move_to(ORIGIN)
        group_18_rect = SurroundingRectangle(group_18, color=YELLOW, buff=0.1)
        # ANIMATION 1: Draw Periodic Table (3s)
        self.play(
            Create(ptable_group, run_time=2, lag_ratio=0.05)
        )
        self.wait(0.5)
        # ANIMATION 2: Highlight Group 18 (2s)
        self.play(
            Create(group_18_rect),
            group_18.animate.set_fill(TEAL, opacity=1.0),
            run_time=1.5
        )
        # Helper function to create Bohr Model
        def create_bohr_atom(element_text, shells, radius_base=0.8):
            atom_group = VGroup()
            # Nucleus
            nucleus = Circle(radius=radius_base/2, color=RED, fill_opacity=1)
            label = Text(element_text, font_size=24).move_to(nucleus)
            atom_group.add(nucleus, label)
            # Shells
            current_radius = radius_base
            outer_shell_ring = None
            electrons_group = VGroup()
            for i, num_electrons in enumerate(shells):
                # Orbit ring
                orbit = Circle(radius=current_radius, color=WHITE, stroke_width=2)
                atom_group.add(orbit)
                # Save outer shell for highlighting
                if i == len(shells) - 1:
                    outer_shell_ring = orbit
                # Electrons
                for e in range(num_electrons):
                    angle = e * (2 * PI / num_electrons)
                    e_x = current_radius * np.cos(angle)
                    e_y = current_radius * np.sin(angle)
                    electron = Circle(radius=0.08, color=YELLOW, fill_opacity=1)
                    electron.move_to([e_x, e_y, 0])
                    electrons_group.add(electron)
                    atom_group.add(electron)
                current_radius += 0.6
            return atom_group, outer_shell_ring, electrons_group
        # Create Neon (2, 8) and Argon (2, 8, 8)
        ne_atom, ne_outer, ne_e = create_bohr_atom("Ne", [2, 8])
        ar_atom, ar_outer, ar_e = create_bohr_atom("Ar", [2, 8, 8])
        # Position atoms
        ne_atom.move_to(LEFT * 3.5)
        ar_atom.move_to(RIGHT * 3.5)
        # ANIMATION 3: Transition squares to Atoms (3s)
        # Fade out table except the two specific squares
        table_fade = VGroup(*[m for m in ptable_group if m is not ne_square and m is not ar_square])
        self.play(
            FadeOut(table_fade),
            FadeOut(group_18_rect),
            ReplacementTransform(ne_square, ne_atom),
            ReplacementTransform(ar_square, ar_atom),
            run_time=2.5
        )
        # ANIMATION 4: Emphasize Full Outer Shells (3.5s)
        # Highlight the outer rings
        self.play(
            ne_outer.animate.set_color(YELLOW).set_stroke(width=6),
            ar_outer.animate.set_color(YELLOW).set_stroke(width=6),
            run_time=1.5
        )
        # Add text label
        full_shell_text = Text("Full Outer Shells", font_size=36, color=YELLOW)
        full_shell_text.move_to(UP * 3)
        self.play(
            Write(full_shell_text),
            ne_atom.animate.scale(1.1),
            ar_atom.animate.scale(1.1),
            run_time=1.5
        )
        self.wait(0.948)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 11.948
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
