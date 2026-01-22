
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
        # ---------------------------------------------------------
        # 1. SETUP: Context from Previous Scene (Trees)
        # ---------------------------------------------------------
        # Create schematic trees to represent the Random Forest output
        def create_mini_tree(color):
            trunk = Rectangle(width=0.2, height=0.6, color=GREY, fill_opacity=1)
            leaves = Triangle(color=color, fill_opacity=1).scale(0.8)
            leaves.next_to(trunk, UP, buff=0)
            return VGroup(trunk, leaves)
        tree1 = create_mini_tree(GREEN).move_to(LEFT * 3)
        tree2 = create_mini_tree(TEAL).move_to(ORIGIN)
        tree3 = create_mini_tree(BLUE).move_to(RIGHT * 3)
        trees = VGroup(tree1, tree2, tree3).shift(UP * 1.5)
        self.add(trees)
        # ---------------------------------------------------------
        # 2. SETUP: Probability Gauge Construction
        # ---------------------------------------------------------
        gauge_radius = 2.2
        thickness = 0.6
        # Create Arcs for the Gauge Zones (Left to Right: Green -> Yellow -> Red)
        # Note: Manim angles are radians. 0 is Right, PI is Left.
        # We draw clockwise (negative angle) starting from Left (PI).
        # Low Risk (Green): 0% to 50%
        sector_green = AnnularSector(
            inner_radius=gauge_radius - thickness,
            outer_radius=gauge_radius,
            angle=-PI/2,
            start_angle=PI,
            color=GREEN,
            fill_opacity=1
        )
        # Medium Risk (Yellow): 50% to 75%
        sector_yellow = AnnularSector(
            inner_radius=gauge_radius - thickness,
            outer_radius=gauge_radius,
            angle=-PI/4,
            start_angle=PI/2,
            color=YELLOW,
            fill_opacity=1
        )
        # High Risk (Red): 75% to 100%
        sector_red = AnnularSector(
            inner_radius=gauge_radius - thickness,
            outer_radius=gauge_radius,
            angle=-PI/4,
            start_angle=PI/4,
            color=RED,
            fill_opacity=1
        )
        gauge_arcs = VGroup(sector_green, sector_yellow, sector_red)
        # Gauge Labels
        label_0 = Text("0%", font_size=16).next_to(sector_green, DL, buff=0.1).shift(RIGHT*0.5)
        label_50 = Text("50%", font_size=16).next_to(sector_green, UP, buff=0.1)
        label_100 = Text("100%", font_size=16).next_to(sector_red, DR, buff=0.1).shift(LEFT*0.5)
        gauge_ticks = VGroup(label_0, label_50, label_100)
        # Needle Assembly
        # Pivot point at the center of curvature (ORIGIN relative to sectors)
        pivot = Circle(radius=0.15, color=WHITE, fill_opacity=1)
        # Needle points Right (0 rad) by default, length fits inside arc
        needle_line = Line(start=ORIGIN, end=RIGHT * (gauge_radius - 0.2), color=WHITE, stroke_width=6)
        needle = VGroup(pivot, needle_line)
        # Rotate needle to start position (0% = Left = PI radians)
        needle.rotate(PI, about_point=ORIGIN)
        # Group entire gauge assembly to position it
        gauge_group = VGroup(gauge_arcs, gauge_ticks, needle)
        gauge_group.move_to(UP * 0.5) # Shift up slightly to leave room for text
        # ---------------------------------------------------------
        # 3. ANIMATION SEQUENCE
        # ---------------------------------------------------------
        # NARRATION: "Based on the aggregate votes, the system generates a real-time risk probability."
        # Action: Trees fade out, Gauge fades in
        self.play(
            FadeOut(trees, shift=UP),
            FadeIn(gauge_group, shift=UP),
            run_time=2.0
        )
        # NARRATION: "It specifically predicts the likelihood of wound infections or developing sepsis..."
        # Action: Needle moves to 85% (High Risk)
        # Calculation: 85% of PI (180 degrees) clockwise
        # Start Angle: PI. Target Change: -0.85 * PI.
        target_rotation = -0.85 * PI
        self.play(
            Rotate(
                needle,
                angle=target_rotation,
                about_point=pivot.get_center(), # Rotate around the pivot
                rate_func=linear
            ),
            run_time=3.5
        )
        # NARRATION: "...distinguishing between high-risk and stable trajectories."
        # Action: Display Text
        text_prob = Text("Sepsis Probability: 85%", font_size=32)
        text_prob.next_to(gauge_group, DOWN, buff=0.5)
        text_risk = Text("Wound Infection Risk: High", font_size=40)
        text_risk.set_color_by_t2c({"High": RED}) # Color 'High' red
        text_risk.next_to(text_prob, DOWN, buff=0.25)
        # Reveal Probability
        self.play(
            Write(text_prob),
            run_time=1.5
        )
        # Reveal Risk Level with emphasis
        self.play(
            FadeIn(text_risk, scale=1.2),
            run_time=1.5
        )
        # Pulse the Red Sector and Risk Text to emphasize danger
        self.play(
            sector_red.animate.set_color(RED_A),
            Indicate(text_risk, color=RED),
            run_time=1.5
        )
        self.play(
            sector_red.animate.set_color(RED),
            run_time=1.0
        )
        # Hold for remaining narration time
        self.wait(3.18)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 14.18
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
