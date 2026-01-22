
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
        # Create Axes
        axes = Axes(
            x_range=[0, 1.2, 0.2],
            y_range=[0, 1.2, 0.2],
            x_length=6,
            y_length=6,
            axis_config={"color": GREY, "include_tip": True},
            tips=True
        ).scale(0.8).to_edge(LEFT, buff=1)
        # Labels for axes (Initial state)
        y_label = Text("True Positive Rate", font_size=24).next_to(axes.y_axis, UP)
        x_label_initial = Text("False Positive Rate", font_size=24).next_to(axes.x_axis, DOWN)
        # Create the scene elements
        self.play(Create(axes), Write(y_label), Write(x_label_initial), run_time=1.5)
        # --- PHASE 1: Highlight X-Axis & Define ---
        # Narration: "The horizontal axis represents the False Positive Rate."
        # Highlight X-axis in RED
        self.play(
            axes.x_axis.animate.set_color(RED),
            x_label_initial.animate.set_color(RED),
            run_time=1.5
        )
        # Refine label to include (1 - Specificity)
        x_label_new = Text("False Positive Rate\n(1 - Specificity)", font_size=24, color=RED, line_spacing=1)
        x_label_new.next_to(axes.x_axis, DOWN)
        self.play(ReplacementTransform(x_label_initial, x_label_new), run_time=1.0)
        # --- PHASE 2: False Alarms (Bell Icon) ---
        # Narration: "This measures the 'false alarms'..."
        # Construct a geometric Warning Bell
        bell_dome = Arc(radius=0.3, start_angle=0, angle=PI, color=YELLOW, stroke_width=4)
        bell_base = Line(LEFT*0.35, RIGHT*0.35, color=YELLOW, stroke_width=4).next_to(bell_dome, DOWN, buff=0)
        bell_clapper = Circle(radius=0.08, color=YELLOW, fill_opacity=1).next_to(bell_base, DOWN, buff=-0.05)
        # Add "sound waves"
        wave_left = Arc(radius=0.5, start_angle=PI/2, angle=PI/4, color=RED).next_to(bell_dome, UL, buff=-0.2)
        wave_right = Arc(radius=0.5, start_angle=PI/4, angle=PI/4, color=RED).next_to(bell_dome, UR, buff=-0.2)
        bell_icon = VGroup(bell_dome, bell_base, bell_clapper, wave_left, wave_right)
        bell_icon.next_to(x_label_new, RIGHT, buff=0.5)
        self.play(FadeIn(bell_icon, shift=UP), run_time=1.0)
        # Animate Bell Ringing (Wiggle)
        # Narration: "...instances where the model predicted a complication for a patient who was actually fine."
        self.play(
            Rotate(bell_icon, angle=0.2, about_point=bell_icon.get_top(), rate_func=wiggle),
            bell_icon.animate.scale(1.2),
            run_time=2.0
        )
        self.play(bell_icon.animate.scale(1/1.2), run_time=0.5)
        # --- PHASE 3: The Trade-Off (Seesaw) ---
        # Narration: "There is always a trade-off between these two."
        # Shift axes to background/fade slightly to make room for the concept visualization
        self.play(
            VGroup(axes, x_label_new, y_label, bell_icon).animate.set_opacity(0.3).to_edge(LEFT),
            run_time=1.0
        )
        # Create Seesaw Mechanics
        fulcrum = Triangle(color=WHITE, fill_opacity=1).scale(0.3)
        fulcrum.to_edge(DR, buff=2).shift(UP*1)
        beam = RoundedRectangle(width=5, height=0.15, corner_radius=0.05, color=BLUE_D, fill_opacity=1)
        beam.next_to(fulcrum, UP, buff=0)
        # Boxes on the seesaw
        # Left side: Sensitivity (Good)
        box_left = Square(side_length=0.8, color=GREEN, fill_opacity=0.5)
        text_left = Text("Sensitivity", font_size=20).next_to(box_left, UP)
        group_left = VGroup(box_left, text_left).move_to(beam.get_left() + UP*0.5 + RIGHT*0.5)
        # Right side: Specificity (The inverse of FPR)
        # Since FPR and Specificity are inverses, as Sensitivity goes UP, Specificity goes DOWN (FPR goes UP).
        box_right = Square(side_length=0.8, color=RED, fill_opacity=0.5)
        text_right = Text("Specificity", font_size=20).next_to(box_right, UP)
        group_right = VGroup(box_right, text_right).move_to(beam.get_right() + UP*0.5 + LEFT*0.5)
        seesaw_system = VGroup(beam, group_left, group_right)
        self.play(
            Create(fulcrum),
            FadeIn(seesaw_system, shift=DOWN),
            run_time=1.5
        )
        # Animate the Trade-off (Tilting)
        # Rotate the beam and the boxes attached to it
        # We want the boxes to stay upright, but for this simple visualization, rotating the whole group is smoother
        # and conveys the "balance" metaphor effectively.
        # Tilt Left Down (High Sensitivity, Low Specificity)
        self.play(
            Rotate(seesaw_system, angle=0.2, about_point=fulcrum.get_top()),
            run_time=1.5
        )
        # Tilt Right Down (Low Sensitivity, High Specificity)
        self.play(
            Rotate(seesaw_system, angle=-0.4, about_point=fulcrum.get_top()),
            run_time=1.5
        )
        # Return to balance
        self.play(
            Rotate(seesaw_system, angle=0.2, about_point=fulcrum.get_top()),
            run_time=1.0
        )
        self.wait(0.868)
        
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
