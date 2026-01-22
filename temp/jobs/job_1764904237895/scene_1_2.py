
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
        # Scene: SLO 1: The Clinical Challenge - Part 2
        # Focus: High glucose impairing immune response at incision site
        # Duration: ~11.5s
        # 1. Setup Stage: Surgical Incision (Tissue boundaries)
        skin_color = RED_E
        tissue_left = Rectangle(height=9, width=5, fill_color=skin_color, fill_opacity=0.6, stroke_width=0)
        tissue_right = Rectangle(height=9, width=5, fill_color=skin_color, fill_opacity=0.6, stroke_width=0)
        tissue_left.to_edge(LEFT, buff=-1)
        tissue_right.to_edge(RIGHT, buff=-1)
        incision_label = Text("Surgical Incision Site", font_size=24, color=WHITE).to_edge(UP, buff=0.5)
        # 2. Glucose Molecules (Hexagons - Visualizing Hyperglycemia)
        # Creating a VGroup of hexagons to represent sugar
        glucose_molecules = VGroup()
        for _ in range(12):
            mol = RegularPolygon(n=6, radius=0.15, color=YELLOW, fill_opacity=0.8, stroke_width=1)
            # Random positions in the gap (the bloodstream/wound)
            x_pos = random.uniform(-2, 2)
            y_pos = random.uniform(-3, 3)
            mol.move_to([x_pos, y_pos, 0])
            glucose_molecules.add(mol)
        glucose_label = Text("Elevated Glucose", font_size=20, color=YELLOW).next_to(incision_label, DOWN)
        # 3. Bacteria (Small Ellipses/Capsules)
        bacteria_group = VGroup()
        for _ in range(5):
            bac = Ellipse(width=0.3, height=0.15, color=GREEN_B, fill_opacity=1, stroke_width=0)
            # Bacteria clustering at the bottom of the wound
            x_pos = random.uniform(-1, 1)
            y_pos = random.uniform(-2.5, -1.5)
            bac.move_to([x_pos, y_pos, 0])
            bac.rotate(random.uniform(0, PI))
            bacteria_group.add(bac)
        # 4. White Blood Cell (Macrophage/Neutrophil)
        # Large cell with a nucleus
        wbc_body = Circle(radius=0.6, color=WHITE, fill_opacity=0.4, stroke_color=GREY)
        wbc_nucleus = Circle(radius=0.25, color=BLUE_E, fill_opacity=0.8, stroke_width=0)
        wbc_nucleus.move_to(wbc_body.get_center() + np.array([0.1, 0.1, 0]))
        wbc = VGroup(wbc_body, wbc_nucleus)
        wbc.move_to([0, 2.5, 0]) # Starts at top
        wbc_label = Text("Impaired White Blood Cell", font_size=20, color=GREY_A).next_to(wbc, RIGHT)
        # --- ANIMATION SEQUENCE ---
        # A. Establish the scene (Incision) - 1.5s
        self.play(
            FadeIn(tissue_left, shift=RIGHT),
            FadeIn(tissue_right, shift=LEFT),
            Write(incision_label),
            run_time=1.5
        )
        # B. Show Hyperglycemia (Glucose appearing) - 2.0s
        self.play(
            FadeIn(glucose_molecules, scale=0.5),
            Write(glucose_label),
            run_time=1.5
        )
        self.wait(0.5)
        # C. Bacteria appear and WBC enters - 2.0s
        self.play(
            Create(bacteria_group, lag_ratio=0.1),
            FadeIn(wbc, shift=DOWN),
            FadeOut(incision_label), # Clean up top
            FadeOut(glucose_label),
            run_time=2.0
        )
        # D. The Conflict: Bacteria multiply, WBC struggles - 5.0s
        # 1. Bacteria Multiplication
        new_bacteria = VGroup()
        for bac in bacteria_group:
            b1 = bac.copy()
            b2 = bac.copy()
            # Position slightly apart
            b1.shift(LEFT * 0.1 + UP * 0.1)
            b2.shift(RIGHT * 0.1 + DOWN * 0.1)
            new_bacteria.add(b1, b2)
        # 2. Glucose blocking WBC (Simulated by moving glucose around WBC)
        glucose_swarm = glucose_molecules.animate.arrange_in_grid(rows=4, cols=3).move_to(wbc.get_center()).scale(0.8)
        # 3. WBC trying to move down but getting stuck
        wbc_struggle = wbc.animate.shift(DOWN * 0.5).set_color(GREY) # Turns greyish to show loss of function
        # Execute complex interaction
        self.play(
            ReplacementTransform(bacteria_group, new_bacteria), # Rapid growth
            wbc_struggle, # Slow movement
            glucose_molecules.animate.move_to(wbc.get_center() + DOWN*0.5).scale(0.9), # Glucose crowding the path
            run_time=2.5
        )
        # Final text explanation
        explanation = Text("Glucose impairs immune migration", font_size=24, color=RED).to_edge(UP)
        self.play(
            Write(explanation),
            Wiggle(new_bacteria, scale_value=1.1, rotation_angle=0.05 * TAU), # Bacteria thriving
            wbc.animate.scale(0.9), # WBC shrinking/failing
            run_time=2.5
        )
        # Subtle drift to finish timeline
        self.play(
            new_bacteria.animate.shift(UP * 0.2),
            FadeOut(tissue_left),
            FadeOut(tissue_right),
            run_time=1.0
        )
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 11.588
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
