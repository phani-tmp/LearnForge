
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
        # Setup geometric parameters for the test tubes
        tube_radius = 0.6
        tube_height = 3.5
        tube_bottom_y = -1.5
        # Function to create a test tube shape
        def create_test_tube(position):
            # Left vertical line
            left_line = Line(
                start=position + UP * (tube_height / 2) + LEFT * tube_radius,
                end=position + DOWN * (tube_height / 2) + LEFT * tube_radius,
                color=WHITE, stroke_width=4
            )
            # Right vertical line
            right_line = Line(
                start=position + UP * (tube_height / 2) + RIGHT * tube_radius,
                end=position + DOWN * (tube_height / 2) + RIGHT * tube_radius,
                color=WHITE, stroke_width=4
            )
            # Bottom arc
            bottom_arc = Arc(
                radius=tube_radius,
                start_angle=PI,
                angle=PI,
                color=WHITE, stroke_width=4,
                arc_center=position + DOWN * (tube_height / 2)
            )
            return VGroup(left_line, right_line, bottom_arc)
        # Function to create fluid inside the tube
        def get_fluid(tube_center, height_val):
            # Determine the top of the fluid
            # Base of the straight part of the tube is at tube_center.y - tube_height/2
            base_y = tube_center[1] - tube_height / 2
            # Create the fluid shape
            # We use a rounded rectangle to fill the rounded bottom, clipped to height
            # However, simpler approach for Manim: A rectangle with rounded bottom corners
            fluid = RoundedRectangle(
                corner_radius=tube_radius - 0.05, # Slightly less than tube to fit inside
                height=height_val + tube_radius, # Add radius to account for the curve
                width=(tube_radius * 2) - 0.1,
                color=BLUE,
                fill_opacity=0.6,
                stroke_width=0
            )
            # Align the bottom of the fluid to the bottom of the tube arc
            # The bottom of the tube arc is at base_y - tube_radius
            fluid.move_to(tube_center + DOWN * (tube_height / 2) + DOWN * (tube_radius / 2) + UP*(height_val/2))
            # Clip the top to be flat (meniscus approximation)
            # We just position it so the bottom aligns with the tube bottom
            fluid.move_to(
                [tube_center[0], base_y - tube_radius + (height_val + tube_radius)/2, 0]
            )
            return fluid
        # 1. Create Objects
        left_pos = LEFT * 2
        right_pos = RIGHT * 2
        # Tubes
        left_tube = create_test_tube(left_pos)
        right_tube = create_test_tube(right_pos)
        # Fluid Levels
        full_height = 3.0
        half_height = 1.5
        left_fluid = get_fluid(left_pos, full_height)
        # ValueTracker for right fluid animation
        right_fluid_tracker = ValueTracker(half_height)
        # Dynamic right fluid
        right_fluid = always_redraw(
            lambda: get_fluid(right_pos, right_fluid_tracker.get_value())
        )
        # Meniscus lines (visual aid)
        left_meniscus = DashedLine(
            start=left_pos + LEFT * tube_radius + UP * (full_height - tube_height/2 - tube_radius),
            end=left_pos + RIGHT * tube_radius + UP * (full_height - tube_height/2 - tube_radius),
            color=BLUE_A
        )
        # Grouping
        scene_objects = VGroup(left_fluid, right_fluid, left_tube, right_tube, left_meniscus)
        # Error Indicator (Red X)
        red_x = VGroup(
            Line(UL, DR, color=RED, stroke_width=8),
            Line(UR, DL, color=RED, stroke_width=8)
        ).scale(1.5)
        # Success Indicator (Green Check)
        green_check = VGroup(
            Line(LEFT, DOWN, color=GREEN, stroke_width=8),
            Line(DOWN, UR + UP, color=GREEN, stroke_width=8) # Elongated right side
        ).scale(0.8).move_to(ORIGIN)
        # Pipette
        pipette_body = Rectangle(height=2, width=0.3, color=GREY, fill_opacity=0.5, stroke_color=WHITE)
        pipette_tip = Triangle(color=GREY, fill_opacity=0.5, stroke_color=WHITE).scale(0.3).rotate(PI)
        pipette_tip.next_to(pipette_body, DOWN, buff=0)
        pipette = VGroup(pipette_body, pipette_tip).move_to(right_pos + UP * 3.5)
        # Text
        text_mass = Text("MATCH THE MASS", font="Arial", weight="BOLD", color=WHITE).to_edge(UP)
        text_sub = Text("Levels must be equal", font="Arial", font_size=24, color=GREY_A).next_to(text_mass, DOWN)
        # 2. Animations
        # Intro: Fade in tubes (1.5s)
        self.play(
            FadeIn(left_tube),
            FadeIn(right_tube),
            FadeIn(left_fluid),
            FadeIn(right_fluid),
            run_time=1.5
        )
        # Show Error (1.5s)
        self.play(Create(red_x), run_time=0.5)
        self.play(red_x.animate.scale(1.1), run_time=0.5)
        self.play(red_x.animate.scale(1/1.1), run_time=0.5)
        # Correction Phase (4.5s)
        # Fade out X, Bring in Pipette
        self.play(
            FadeOut(red_x),
            pipette.animate.move_to(right_pos + UP * 2.0),
            run_time=1.0
        )
        # Fill the tube
        self.play(
            right_fluid_tracker.animate.set_value(full_height),
            run_time=2.5,
            rate_func=linear
        )
        # Move Pipette away
        self.play(
            pipette.animate.move_to(right_pos + UP * 5),
            run_time=1.0
        )
        # Success Phase (2.5s)
        self.play(
            Create(green_check),
            Write(text_mass),
            run_time=1.0
        )
        self.play(FadeIn(text_sub), run_time=0.5)
        # Highlight the matching levels
        match_line = Line(
            left_pos + LEFT*tube_radius + UP*(full_height - tube_height/2 - tube_radius),
            right_pos + RIGHT*tube_radius + UP*(full_height - tube_height/2 - tube_radius),
            color=YELLOW
        )
        self.play(Create(match_line), run_time=1.0)
        # Hold for final narration logic (2.4s to hit ~12.4s total)
        self.wait(2.404)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 12.404
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
