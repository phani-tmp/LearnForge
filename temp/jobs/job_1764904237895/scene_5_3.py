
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
        # Scene: SLO 5: Dataset Composition: Demographics, Clinical Markers, and Surgical Details - Part 3
        # Theme: Clean, Geometric, Medical/Data Science
        # Duration: ~14.5 seconds
        # 1. SETUP & VIALS (0s - 4s)
        # Create blood vials on the left side
        vial_group = VGroup()
        # Helper to create a vial
        def create_vial(label_text, color):
            # Glass tube
            tube = RoundedRectangle(corner_radius=0.2, height=2.0, width=0.8)
            tube.set_stroke(GREY_B, 4)
            tube.set_fill(BLACK, 0.2)
            # Cap
            cap = Rectangle(height=0.2, width=0.9)
            cap.set_fill(GREY_A, 1)
            cap.set_stroke(GREY_A, 0)
            cap.next_to(tube, UP, buff=0)
            # Liquid (Start empty/low)
            liquid = Rectangle(height=0.1, width=0.7)
            liquid.set_stroke(width=0)
            liquid.set_fill(color, 0.8)
            liquid.move_to(tube.get_bottom() + UP * 0.1)
            # Target Liquid (Full)
            liquid_full = Rectangle(height=1.5, width=0.7)
            liquid_full.set_stroke(width=0)
            liquid_full.set_fill(color, 0.8)
            liquid_full.move_to(tube.get_bottom() + UP * 0.8) # Center based on new height
            # Label
            label = Text(label_text, font_size=20, color=WHITE)
            label.next_to(cap, UP, buff=0.2)
            return VGroup(tube, cap, liquid, label), liquid, liquid_full
        # Create two vials
        vial1_all, v1_liq_start, v1_liq_end = create_vial("HbA1c", RED)
        vial2_all, v2_liq_start, v2_liq_end = create_vial("Glucose", YELLOW)
        # Position vials
        vial1_all.move_to(LEFT * 4 + DOWN * 0.5)
        vial2_all.next_to(vial1_all, RIGHT, buff=0.8)
        # Animation: Appear and Fill
        self.play(FadeIn(vial1_all), FadeIn(vial2_all), run_time=1.5)
        self.play(
            Transform(v1_liq_start, v1_liq_end),
            Transform(v2_liq_start, v2_liq_end),
            run_time=2.0
        )
        # 2. LINE GRAPH (4s - 9s)
        # Create axes and plot for glucose monitoring
        axes = Axes(
            x_range=[0, 10, 2],
            y_range=[0, 10, 2],
            x_length=5,
            y_length=3,
            axis_config={"color": GREY},
            tips=False
        ).to_edge(RIGHT, buff=1.0).shift(UP * 0.5)
        # Labels for axes
        x_label = Text("Time", font_size=16).next_to(axes.x_axis, DOWN)
        y_label = Text("mg/dL", font_size=16).next_to(axes.y_axis, LEFT).rotate(90 * DEGREES)
        # Create a fluctuating curve
        curve = axes.plot(
            lambda x: 5 + 2 * np.sin(x) + 0.5 * np.cos(3 * x),
            color=BLUE,
            x_range=[0, 10]
        )
        graph_group = VGroup(axes, x_label, y_label, curve)
        self.play(Create(axes), Write(x_label), Write(y_label), run_time=1.5)
        self.play(Create(curve), run_time=2.5, rate_func=linear)
        # 3. CHEMICAL STRUCTURES & DATA STREAM (9s - 14.5s)
        # Create geometric representations of biomarkers (Hexagons)
        def create_molecule(color):
            hex_shape = RegularPolygon(n=6, color=color, stroke_width=4).scale(0.4)
            # Add internal circle to look like aromatic ring
            inner = Circle(radius=0.25, color=color, stroke_width=2)
            # Add some bond lines
            bond1 = Line(hex_shape.get_vertices()[0], hex_shape.get_vertices()[0] + UR * 0.3, color=color)
            bond2 = Line(hex_shape.get_vertices()[3], hex_shape.get_vertices()[3] + DL * 0.3, color=color)
            return VGroup(hex_shape, inner, bond1, bond2)
        mol1 = create_molecule(GREEN).move_to(vial1_all.get_center())
        mol2 = create_molecule(TEAL).move_to(graph_group.get_center())
        mol3 = create_molecule(BLUE).move_to(vial2_all.get_center())
        # Label for markers
        marker_label = Text("Inflammatory Markers", font_size=24, color=GREEN)
        marker_label.to_edge(UP, buff=1.0)
        # Data Stream Visualization (Arrow indicating flow to dataset)
        stream_arrow = Arrow(LEFT, RIGHT, color=WHITE).set_length(10).to_edge(DOWN, buff=0.5)
        stream_text = Text("Data Stream", font_size=24).next_to(stream_arrow, UP, buff=0.1)
        # Animation: Molecules appear and flow into the stream
        self.play(
            FadeIn(marker_label),
            FadeIn(stream_arrow),
            FadeIn(stream_text),
            FadeIn(mol1), FadeIn(mol2), FadeIn(mol3),
            run_time=1.5
        )
        # Move molecules into the stream line
        target_point_1 = stream_arrow.get_start() + RIGHT * 2 + UP * 0.5
        target_point_2 = stream_arrow.get_start() + RIGHT * 5 + UP * 0.5
        target_point_3 = stream_arrow.get_start() + RIGHT * 8 + UP * 0.5
        self.play(
            mol1.animate.move_to(target_point_1).scale(0.7),
            mol2.animate.move_to(target_point_2).scale(0.7),
            mol3.animate.move_to(target_point_3).scale(0.7),
            run_time=2.0
        )
        # Final subtle flow
        self.play(
            mol1.animate.shift(RIGHT * 1),
            mol2.animate.shift(RIGHT * 1),
            mol3.animate.shift(RIGHT * 1),
            run_time=1.5
        )
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 14.492
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
