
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
        # Setup the stylized surgical incision (Cross section view)
        # Skin layers represented by rectangles
        skin_left = Rectangle(width=4, height=5, color=RED_E, fill_opacity=0.3)
        skin_left.set_fill(color=RED_A)
        skin_left.move_to(LEFT * 2.1)
        skin_right = Rectangle(width=4, height=5, color=RED_E, fill_opacity=0.3)
        skin_right.set_fill(color=RED_A)
        skin_right.move_to(RIGHT * 2.1)
        # The incision site is the gap in the middle
        incision_site = VGroup(skin_left, skin_right)
        incision_label = Text("Surgical Incision Site", font_size=24, color=GREY_A).next_to(incision_site, UP)
        # 1. Zoom in on incision (0s - 3s)
        self.play(
            FadeIn(incision_site),
            Write(incision_label),
            run_time=2
        )
        self.play(
            incision_site.animate.scale(1.1),
            run_time=1
        )
        # 2. Glucose Molecules (High Blood Sugar) (3s - 7s)
        # Creating a "cloud" of glucose molecules (Hexagons)
        glucose_group = VGroup()
        for i in range(40):
            # Random positioning within the skin tissue, avoiding the immediate center gap initially
            x_pos = random.uniform(-4, -0.5) if i % 2 == 0 else random.uniform(0.5, 4)
            y_pos = random.uniform(-2.5, 2.5)
            mol = RegularPolygon(n=6, radius=0.15, color=YELLOW, fill_opacity=0.6)
            mol.move_to([x_pos, y_pos, 0])
            glucose_group.add(mol)
        glucose_text = Text("High Glucose", font_size=20, color=YELLOW).to_corner(UL)
        self.play(
            FadeIn(glucose_text),
            LaggedStart(*[FadeIn(m, shift=DOWN*0.5) for m in glucose_group], lag_ratio=0.05),
            run_time=3
        )
        # 3. Immune Response Impairment (7s - 11s)
        # White Blood Cells (WBCs) trying to get to the center but blocked
        wbc_group = VGroup()
        for i in range(4):
            # WBCs are larger, blue circles
            cell = Circle(radius=0.35, color=BLUE_E, fill_opacity=0.8)
            nucleus = Circle(radius=0.15, color=BLACK, fill_opacity=0.3)
            wbc = VGroup(cell, nucleus)
            # Start from outer edges
            start_x = -3.5 if i < 2 else 3.5
            start_y = -1.5 + i
            wbc.move_to([start_x, start_y, 0])
            wbc_group.add(wbc)
        wbc_label = Text("Immune Cells (Impaired)", font_size=20, color=BLUE).next_to(glucose_text, DOWN)
        self.play(FadeIn(wbc_label), FadeIn(wbc_group), run_time=1)
        # Animate crowding: WBCs try to move to ORIGIN, Glucose jitters in the way
        # We move WBCs only slightly inward to show "slowed" movement
        wbc_target_positions = [
            [-2.0, -1.5, 0], [-2.0, -0.5, 0], [2.0, 0.5, 0], [2.0, 1.5, 0]
        ]
        animations = []
        # WBCs struggle forward
        for wbc, target in zip(wbc_group, wbc_target_positions):
            animations.append(wbc.animate.move_to(target))
        # Glucose jitters/crowds
        for mol in glucose_group:
            # Random small wiggle
            rand_vec = [random.uniform(-0.3, 0.3), random.uniform(-0.3, 0.3), 0]
            animations.append(mol.animate.shift(rand_vec))
        self.play(*animations, run_time=3, rate_func=linear)
        # 4. Bacteria Thrive/Infection (11s - 14.25s)
        # Bacteria appear in the center gap (where WBCs couldn't reach)
        bacteria_group = VGroup()
        for i in range(15):
            # Pill shape (rounded rectangle essentially)
            bact = RoundedRectangle(corner_radius=0.1, width=0.3, height=0.15, color=GREEN, fill_opacity=1)
            # Position in the gap (x between -0.2 and 0.2)
            b_x = random.uniform(-0.3, 0.3)
            b_y = random.uniform(-2, 2)
            bact.move_to([b_x, b_y, 0])
            bact.rotate(random.uniform(0, 6.28)) # Random rotation
            bacteria_group.add(bact)
        infection_text = Text("Bacteria Thrive", font_size=24, color=RED).move_to(ORIGIN).to_edge(DOWN)
        # Visual cue for inflammation: Edges of skin turn red
        self.play(
            FadeIn(bacteria_group, scale=0.5),
            skin_left.animate.set_stroke(RED, width=8).set_fill(RED, opacity=0.6),
            skin_right.animate.set_stroke(RED, width=8).set_fill(RED, opacity=0.6),
            Write(infection_text),
            run_time=3.25
        )
        # Final hold to fill time
        self.wait(0.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 14.252
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
