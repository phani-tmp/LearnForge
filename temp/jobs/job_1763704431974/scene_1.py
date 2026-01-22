
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Scene 1: Visualize Big Bang Nu", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # 1. Setup Title and Status Text
        title = Text("Big Bang Nucleosynthesis", font_size=40, color=WHITE).to_edge(UP)
        status_text = Text("Hot Subatomic Soup", font_size=28, color=YELLOW).to_edge(DOWN)
        self.play(Write(title), FadeIn(status_text), run_time=1)
        # 2. Create the "Soup" (Random scattered particles)
        # Protons = RED Circles, Neutrons = BLUE Circles
        protons = VGroup(*[Circle(radius=0.2, color=RED, fill_opacity=1) for _ in range(5)])
        neutrons = VGroup(*[Circle(radius=0.2, color=BLUE, fill_opacity=1) for _ in range(5)])
        # Manually scatter them for the "chaos" look
        for p in protons:
            p.move_to([random.uniform(-4, 4), random.uniform(-1.5, 1.5), 0])
        for n in neutrons:
            n.move_to([random.uniform(-4, 4), random.uniform(-1.5, 1.5), 0])
        self.play(Create(protons), Create(neutrons), run_time=1)
        # 3. Cooling Phase - Transform Text
        cooling_text = Text("Cooling... Protons & Neutrons bond", font_size=28, color=GREEN).to_edge(DOWN)
        self.play(
            Transform(status_text, cooling_text),
            # Simulate slowing down/drift
            protons.animate.scale(0.9),
            neutrons.animate.scale(0.9),
            run_time=1
        )
        # 4. Formation of Nuclei
        # Target: Hydrogen (1 Proton) on Left, Helium (2P + 2N) on Right
        # Hydrogen Position
        h_pos = LEFT * 3
        # Helium Position
        he_pos = RIGHT * 3
        # Define target positions for Helium cluster (tightly packed)
        he_p1_target = he_pos + UL * 0.15
        he_p2_target = he_pos + DR * 0.15
        he_n1_target = he_pos + UR * 0.15
        he_n2_target = he_pos + DL * 0.15
        # Animate particles moving to targets
        self.play(
            # Move 1 Proton to become Hydrogen
            protons[0].animate.move_to(h_pos),
            # Move 2 Protons and 2 Neutrons to become Helium
            protons[1].animate.move_to(he_p1_target),
            protons[2].animate.move_to(he_p2_target),
            neutrons[0].animate.move_to(he_n1_target),
            neutrons[1].animate.move_to(he_n2_target),
            # Fade out leftover particles (representing the rest of the universe)
            FadeOut(protons[3:]),
            FadeOut(neutrons[2:]),
            run_time=2
        )
        # 5. Final Labels and Explanation
        final_text = Text("First Nuclei Formed", font_size=28, color=WHITE).to_edge(DOWN)
        h_label = Text("Hydrogen", font_size=24, color=RED).next_to(protons[0], UP)
        he_label = Text("Helium", font_size=24, color=BLUE).next_to(he_pos, UP, buff=0.5)
        # Draw a box around Helium to emphasize the nucleus structure
        he_box = Square(side_length=1.2, color=WHITE).move_to(he_pos)
        self.play(
            Transform(status_text, final_text),
            Write(h_label),
            Write(he_label),
            Create(he_box),
            run_time=1.5
        )
        self.wait(1)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
