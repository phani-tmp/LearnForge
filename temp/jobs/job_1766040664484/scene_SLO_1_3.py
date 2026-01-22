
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

class MyScene(ThreeDScene):
    def construct(self):
        # NO HEADER - Handled by UI
        
        # Main Content
        # Scene 1: Visualizing the Imbalance Error - Part 3
        # Duration: ~14.132 seconds
        # 1. SETUP OBJECTS
        # -----------------------------------------
        # Define dimensions
        tube_width = 1.2
        tube_height = 4.0
        tube_corner_radius = 0.6
        liquid_color = BLUE
        glass_color = GREY_B
        # Create Tube Geometry Function
        def create_test_tube():
            # Main body
            body = RoundedRectangle(
                corner_radius=tube_corner_radius,
                height=tube_height,
                width=tube_width,
                color=glass_color,
                stroke_width=4
            )
            # Remove top edge to make it open (visual trick: cover with black line or just leave as is)
            # For simplicity in Manim geometric style, a rounded rect is acceptable as a tube
            # We will add a rim
            rim = Line(
                start=body.get_corner(UL) + LEFT * 0.1, 
                end=body.get_corner(UR) + RIGHT * 0.1, 
                color=glass_color, 
                stroke_width=4
            )
            return VGroup(body, rim)
        # Left Tube (Half Full)
        tube_left = create_test_tube().move_to(LEFT * 2)
        liq_left_max_height = tube_height - 0.5
        liq_left_start_height = liq_left_max_height / 2
        liquid_left = RoundedRectangle(
            corner_radius=tube_corner_radius - 0.1,
            height=liq_left_start_height,
            width=tube_width - 0.2,
            color=liquid_color,
            fill_opacity=0.6,
            stroke_width=0
        )
        # Align liquid to bottom of tube
        liquid_left.move_to(tube_left[0].get_bottom() + UP * (liq_left_start_height/2 + 0.1))
        # Right Tube (Full)
        tube_right = create_test_tube().move_to(RIGHT * 2)
        liquid_right = RoundedRectangle(
            corner_radius=tube_corner_radius - 0.1,
            height=liq_left_max_height,
            width=tube_width - 0.2,
            color=liquid_color,
            fill_opacity=0.6,
            stroke_width=0
        )
        liquid_right.move_to(tube_right[0].get_bottom() + UP * (liq_left_max_height/2 + 0.1))
        # Grouping
        system_left = VGroup(liquid_left, tube_left)
        system_right = VGroup(liquid_right, tube_right)
        # Error Indicator (Red X)
        line1 = Line(ORIGIN, UL + UR, color=RED, stroke_width=8).scale(0.8)
        line2 = Line(ORIGIN, UR + UL, color=RED, stroke_width=8).scale(0.8)
        # Fix geometric orientation for X
        line1 = Line(DL, UR, color=RED, stroke_width=10).scale(1.5)
        line2 = Line(UL, DR, color=RED, stroke_width=10).scale(1.5)
        error_x = VGroup(line1, line2).move_to(ORIGIN)
        # Success Indicator (Green Checkmark)
        # Constructed geometrically
        check_long = Line(ORIGIN, UR, color=GREEN, stroke_width=10).scale(1.2)
        check_short = Line(ORIGIN, UL + DOWN, color=GREEN, stroke_width=10).scale(0.6).move_to(check_long.get_start() + UL*0.3 + LEFT*0.1)
        # Adjusting checkmark shape
        check_lines = VGroup(Line(LEFT, DOWN, color=GREEN, stroke_width=12), Line(DOWN, UR*2, color=GREEN, stroke_width=12))
        checkmark = check_lines.move_to(ORIGIN).scale(0.8)
        # Pipette
        pipette_body = Rectangle(height=2, width=0.3, color=GREY, fill_opacity=0.5, stroke_width=2)
        pipette_tip = Triangle(color=GREY, fill_opacity=0.5, stroke_width=2).scale(0.3).rotate(PI).next_to(pipette_body, DOWN, buff=0)
        pipette = VGroup(pipette_body, pipette_tip).rotate(PI/6).move_to(tube_left.get_top() + UP * 2 + RIGHT * 0.5)
        # Text
        text_match = Text("MATCH THE MASS", font_size=48, weight=BOLD, color=WHITE).to_edge(UP, buff=1.0)
        text_sub = Text("Equal Liquid Levels", font_size=32, color=BLUE_B).next_to(text_match, DOWN)
        # 2. ANIMATION SEQUENCE
        # -----------------------------------------
        # Phase 1: Establish the Problem (0s - 4s)
        # Narration: "Positioning is not the only factor; the weight must also be identical."
        self.play(
            FadeIn(system_left, shift=UP),
            FadeIn(system_right, shift=UP),
            run_time=1.5
        )
        self.play(Create(error_x), run_time=0.5)
        self.wait(2) # "If one tube is half-full..."
        # Phase 2: The Correction (4s - 9s)
        # Narration: "You must fill every opposing tube..."
        self.play(
            FadeIn(pipette, shift=DOWN),
            run_time=1.0
        )
        # Animate Drops and Filling
        # We simulate drops falling and the liquid growing
        drops = VGroup()
        for i in range(5):
            d = Circle(radius=0.05, color=liquid_color, fill_opacity=1).move_to(pipette_tip.get_bottom())
            drops.add(d)
        # Animation: Liquid grows while drops fall
        # Calculate target height (same as right tube)
        target_height = liq_left_max_height
        growth_amount = target_height - liq_left_start_height
        # We define a custom animation for the liquid growing
        # Note: stretch_to_fit_height changes the center, so we use about_edge=DOWN
        self.play(
            liquid_left.animate.stretch_to_fit_height(target_height, about_edge=DOWN),
            # Simple drop animation loop illusion
            MoveAlongPath(drops[0], Line(pipette_tip.get_bottom(), liquid_left.get_top())),
            run_time=4.0,
            rate_func=linear
        )
        # Phase 3: Verification (9s - 14.132s)
        # Narration: "...to the exact same liquid level."
        self.play(FadeOut(pipette), FadeOut(drops[0]), run_time=0.5)
        # Transform X to Checkmark
        self.play(
            ReplacementTransform(error_x, checkmark),
            run_time=1.0
        )
        # Show Emphasis Text
        self.play(
            Write(text_match),
            FadeIn(text_sub, shift=UP),
            run_time=1.5
        )
        # Highlight equality with a line
        level_line = DashedLine(
            start=liquid_left.get_top() + LEFT, 
            end=liquid_right.get_top() + RIGHT, 
            color=YELLOW
        )
        self.play(Create(level_line), run_time=1.0)
        self.wait(2.132) # Fill remaining time
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 14.132
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
