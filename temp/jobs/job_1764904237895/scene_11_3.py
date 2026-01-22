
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
        # Scene: SLO 11: Performance Results: High Accuracy Rates for Sepsis and Wound Infection - Part 3
        # Duration: Approximately 11 seconds
        card = RoundedRectangle(corner_radius=0.3, width=5, height=6, color=BLUE_C, fill_opacity=0.1)
        title = Text("Wound Infection", font_size=32, color=BLUE_A).next_to(card.get_top(), DOWN, buff=0.4)
        # Abstract Surgical Site / Wound Representation
        # A circle representing the site area
        site_boundary = Circle(radius=1.5, color=GREY_B, stroke_opacity=0.5).move_to(card.get_center())
        # A stylized incision (abstract geometric representation)
        incision_main = Line(start=LEFT*0.8, end=RIGHT*0.8, color=GREY_A, stroke_width=4)
        stitch_1 = Line(UP*0.2, DOWN*0.2, color=GREY_A).move_to(incision_main.get_center() + LEFT*0.4)
        stitch_2 = Line(UP*0.2, DOWN*0.2, color=GREY_A).move_to(incision_main.get_center())
        stitch_3 = Line(UP*0.2, DOWN*0.2, color=GREY_A).move_to(incision_main.get_center() + RIGHT*0.4)
        wound_group = VGroup(incision_main, stitch_1, stitch_2, stitch_3).move_to(site_boundary.get_center())
        # Grouping the static elements
        display_group = VGroup(card, title, site_boundary, wound_group).move_to(ORIGIN)
        # Animation 1: Setup (2 seconds)
        self.play(
            FadeIn(card),
            Write(title),
            Create(site_boundary),
            Create(wound_group),
            run_time=2
        )
        # Animation 2: Data Points Flow (Abstract Data)
        # Creating a stream of data points flowing into the site
        data_points = VGroup()
        start_positions = [
            card.get_corner(UL) + RIGHT*0.5 + DOWN*1,
            card.get_corner(UR) + LEFT*0.5 + DOWN*1.5,
            card.get_left() + RIGHT*0.2,
            card.get_right() + LEFT*0.2,
            card.get_bottom() + UP*1
        ]
        # Create dots
        for i in range(15):
            dot = Dot(radius=0.06, color=BLUE_D)
            # Randomize start slightly around the defined positions
            start_pos = start_positions[i % len(start_positions)]
            dot.move_to(start_pos)
            data_points.add(dot)
        # Animate dots flowing to the wound (3 seconds)
        # "Identifying subtle patterns..."
        self.play(
            LaggedStart(
                *[
                    dot.animate(run_time=2, rate_func=smooth).move_to(site_boundary.get_center() + np.array([np.sin(i), np.cos(i), 0])*0.3)
                    for i, dot in enumerate(data_points)
                ],
                lag_ratio=0.1
            ),
            run_time=3
        )
        # Animation 3: Risk Detection (Color Change) (2 seconds)
        # "...signal developing issues..."
        # Turn dots and wound red
        self.play(
            data_points.animate.set_color(RED),
            wound_group.animate.set_color(RED),
            site_boundary.animate.set_color(RED_E).set_stroke(width=4),
            run_time=2
        )
        # Animation 4: Warning Notification (3.94 seconds)
        # "...before they escalate."
        warning_box = RoundedRectangle(corner_radius=0.1, width=3.5, height=1, color=RED, fill_color=BLACK, fill_opacity=0.9)
        warning_text = Text("RISK DETECTED", color=RED, font_size=24, weight=BOLD)
        warning_group = VGroup(warning_box, warning_text).move_to(card.get_bottom() + UP*1)
        self.play(
            FadeIn(warning_group, shift=UP*0.5),
            Wiggle(wound_group, scale_value=1.1, rotation_angle=0.05 * TAU),
            run_time=1.5
        )
        # Pulse the warning
        self.play(
            warning_box.animate.set_fill(RED, opacity=0.3),
            Flash(warning_group, color=RED, line_length=0.2, num_lines=8),
            run_time=1.5
        )
        self.wait(0.94)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 10.94
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
