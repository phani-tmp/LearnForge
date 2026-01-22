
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
        # Scene 2: Symmetry Is Key - The 120-Degree Triangle Correction - Part 2
        # 1. Setup Objects
        # Define properties for the test tubes
        tube_width = 1.2
        tube_height = 4.0
        tube_radius = tube_width / 2.0
        glass_color = GREY_B
        liquid_color = BLUE_D
        # Helper function to create the glass tube shape (U-shape)
        def create_glass_tube():
            left_line = Line(UP * (tube_height / 2), DOWN * (tube_height / 2 - tube_radius))
            right_line = Line(UP * (tube_height / 2), DOWN * (tube_height / 2 - tube_radius))
            bottom_arc = Arc(radius=tube_radius, start_angle=PI, angle=-PI)
            # Align parts
            left_line.move_to(LEFT * tube_radius + UP * (tube_radius/2))
            right_line.move_to(RIGHT * tube_radius + UP * (tube_radius/2))
            bottom_arc.next_to(left_line, DOWN, buff=0, aligned_edge=LEFT)
            # Group and style
            glass = VGroup(left_line, right_line, bottom_arc)
            glass.set_stroke(glass_color, width=6)
            return glass
        # Create Left and Right Tubes
        left_tube_glass = create_glass_tube().move_to(LEFT * 2.5)
        right_tube_glass = create_glass_tube().move_to(RIGHT * 2.5)
        # 2. Create Liquids
        # Strategy: Use RoundedRectangle to simulate liquid in a round-bottom tube
        # Right liquid (Full/Target)
        right_liquid_height = 3.0
        right_liquid = RoundedRectangle(
            corner_radius=tube_radius - 0.1,
            height=right_liquid_height,
            width=tube_width - 0.2
        )
        right_liquid.set_fill(liquid_color, opacity=0.8).set_stroke(width=0)
        # Align bottom of liquid to bottom of tube glass
        right_liquid.move_to(right_tube_glass.get_bottom() + UP * (right_liquid_height/2) + UP * 0.1)
        # Left liquid (Half-full/Start)
        left_liquid_start_height = 1.5
        left_liquid = RoundedRectangle(
            corner_radius=tube_radius - 0.1,
            height=left_liquid_start_height,
            width=tube_width - 0.2
        )
        left_liquid.set_fill(liquid_color, opacity=0.8).set_stroke(width=0)
        left_liquid.move_to(left_tube_glass.get_bottom() + UP * (left_liquid_start_height/2) + UP * 0.1)
        # Group tubes for animation
        left_assembly = VGroup(left_liquid, left_tube_glass)
        right_assembly = VGroup(right_liquid, right_tube_glass)
        # 3. Create Indicators (X and Check)
        # Red X
        cross_line1 = Line(UL, DR).set_color(RED).set_stroke(width=8)
        cross_line2 = Line(UR, DL).set_color(RED).set_stroke(width=8)
        error_x = VGroup(cross_line1, cross_line2).scale(1.5)
        error_x.move_to(ORIGIN)
        # Green Checkmark
        check_line1 = Line(LEFT, DOWN).set_color(GREEN).set_stroke(width=8)
        check_line2 = Line(DOWN, UP + RIGHT * 2).set_color(GREEN).set_stroke(width=8)
        checkmark = VGroup(check_line1, check_line2).scale(0.8)
        checkmark.move_to(ORIGIN)
        # Text
        match_text = Text("MATCH THE MASS", font="Arial", weight="BOLD").scale(0.8)
        match_text.to_edge(UP, buff=1.0)
        match_text.set_color(WHITE)
        # Meniscus Line (Dashed line indicating target level)
        meniscus_y = right_liquid.get_top()[1]
        meniscus_line = DashedLine(
            start=LEFT * 4, 
            end=RIGHT * 4, 
            dash_length=0.2
        ).set_color(YELLOW).set_opacity(0.7)
        meniscus_line.move_to(UP * meniscus_y)
        # 4. Animation Sequence
        # Initial Fade In (0s - 2s)
        self.play(
            FadeIn(left_assembly, shift=UP),
            FadeIn(right_assembly, shift=UP),
            run_time=1.5
        )
        # Show Error State (2s - 5s)
        # "One is half-full, the other is full."
        self.play(Create(error_x), run_time=0.5)
        self.wait(2.5) 
        # Transition to Correction (5s - 10s)
        # "You must fill them..."
        self.play(FadeOut(error_x), run_time=0.5)
        # Animate liquid pouring (Left liquid grows to match right)
        # We calculate the target object for the transform
        left_liquid_target = RoundedRectangle(
            corner_radius=tube_radius - 0.1,
            height=right_liquid_height,
            width=tube_width - 0.2
        )
        left_liquid_target.set_fill(liquid_color, opacity=0.8).set_stroke(width=0)
        left_liquid_target.move_to(left_tube_glass.get_bottom() + UP * (right_liquid_height/2) + UP * 0.1)
        self.play(
            Transform(left_liquid, left_liquid_target),
            run_time=3.0,
            rate_func=linear
        )
        # Show Meniscus Line and Text (10s - 14.9s)
        # "...exact same meniscus line."
        self.play(
            Create(meniscus_line),
            run_time=1.5
        )
        self.play(
            GrowFromCenter(checkmark),
            Write(match_text),
            run_time=1.5
        )
        # Final hold to fill time
        self.wait(3.924)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 14.924
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
