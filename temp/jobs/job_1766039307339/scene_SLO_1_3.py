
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
        # Scene 1: The Imbalance Error - Random Placement and 'Err 01' - Part 3
        # Duration: ~14 seconds
        # Define the bench line
        bench_y = -2.0
        bench = Line(start=LEFT * 4, end=RIGHT * 4, color=GREY).move_to(UP * bench_y)
        # Tube Parameters
        tube_width = 1.0
        tube_height = 3.5
        tube_radius = tube_width / 2
        left_tube_x = -1.5
        right_tube_x = 1.5
        # --- Helper to create a tube outline ---
        # Since we cannot define classes/methods outside, we build them procedurally
        # Left Tube Outline
        l_line_L = Line(start=UP * tube_height, end=ORIGIN).shift(LEFT * tube_radius)
        r_line_L = Line(start=UP * tube_height, end=ORIGIN).shift(RIGHT * tube_radius)
        bottom_arc_L = Arc(radius=tube_radius, start_angle=PI, angle=PI)
        left_tube_outline = VGroup(l_line_L, bottom_arc_L, r_line_L)
        left_tube_outline.set_stroke(WHITE, 4)
        left_tube_outline.move_to(UP * (bench_y + tube_radius + 0.1) + RIGHT * left_tube_x)
        # Right Tube Outline
        l_line_R = Line(start=UP * tube_height, end=ORIGIN).shift(LEFT * tube_radius)
        r_line_R = Line(start=UP * tube_height, end=ORIGIN).shift(RIGHT * tube_radius)
        bottom_arc_R = Arc(radius=tube_radius, start_angle=PI, angle=PI)
        right_tube_outline = VGroup(l_line_R, bottom_arc_R, r_line_R)
        right_tube_outline.set_stroke(WHITE, 4)
        right_tube_outline.move_to(UP * (bench_y + tube_radius + 0.1) + RIGHT * right_tube_x)
        # --- Liquid Logic ---
        # Liquid Color
        liq_color = BLUE
        liq_opacity = 0.6
        # Right Liquid (Full - Fixed)
        # It consists of a semi-circle at the bottom and a rectangle on top
        r_liq_base = Circle(radius=tube_radius - 0.05).set_fill(liq_color, liq_opacity).set_stroke(width=0)
        r_liq_base.move_to(right_tube_outline.get_bottom() + UP * tube_radius)
        # Full height rectangle
        r_liq_rect = Rectangle(width=tube_width - 0.1, height=tube_height - 0.5)
        r_liq_rect.set_fill(liq_color, liq_opacity).set_stroke(width=0)
        r_liq_rect.next_to(r_liq_base, UP, buff=0).shift(DOWN * (tube_radius)) # Align properly
        # Group right liquid
        right_liquid = VGroup(r_liq_base, r_liq_rect)
        # Left Liquid (Dynamic)
        # We use a ValueTracker to control the height of the rectangular part
        fill_tracker = ValueTracker(1.0) # Start 50% roughly
        # Base of left liquid (static relative to tube)
        l_liq_base = Circle(radius=tube_radius - 0.05).set_fill(liq_color, liq_opacity).set_stroke(width=0)
        l_liq_base.move_to(left_tube_outline.get_bottom() + UP * tube_radius)
        # Dynamic rectangular part
        def get_left_liquid_rect():
            h = fill_tracker.get_value()
            rect = Rectangle(width=tube_width - 0.1, height=h)
            rect.set_fill(liq_color, liq_opacity).set_stroke(width=0)
            # Position: bottom of rect at center of base circle
            rect.next_to(l_liq_base, UP, buff= -1 * (tube_radius - 0.05)) 
            # Fix overlap visual by shifting up slightly to sit on the equator of the base
            rect.move_to(l_liq_base.get_center() + UP * (h/2))
            return rect
        left_liquid_rect = always_redraw(get_left_liquid_rect)
        # --- Indicators ---
        # Red X
        red_x_1 = Line(UL, DR).scale(1.5)
        red_x_2 = Line(UR, DL).scale(1.5)
        red_x = VGroup(red_x_1, red_x_2).set_color(RED).set_stroke(width=10)
        red_x.move_to(UP * 1) # Center between tubes
        # Green Check
        check_1 = Line(LEFT, DOWN).scale(0.5)
        check_2 = Line(DOWN, UP + RIGHT * 2).scale(0.5)
        # Manual checkmark shape construction
        check_points = [
            LEFT * 0.5 + UP * 0.2,
            DOWN * 0.5,
            RIGHT * 0.8 + UP * 0.8
        ]
        green_check = VGroup(
            Line(check_points[0], check_points[1]),
            Line(check_points[1], check_points[2])
        ).set_color(GREEN).set_stroke(width=10).move_to(red_x.get_center())
        # Text
        match_text = Text("MATCH THE MASS", font_size=36, color=YELLOW)
        match_text.to_edge(UP)
        # --- Animation Sequence ---
        # 1. Setup Scene (2s)
        self.play(Create(bench), run_time=1)
        self.play(
            Create(left_tube_outline),
            Create(right_tube_outline),
            FadeIn(r_liq_base),
            FadeIn(r_liq_rect),
            FadeIn(l_liq_base),
            FadeIn(left_liquid_rect),
            run_time=1
        )
        # 2. The Imbalance Error (3s)
        # "One tube is full, the other is half-empty."
        self.wait(0.5)
        self.play(Create(red_x), run_time=0.5)
        self.play(
            red_x.animate.scale(1.2),
            rate_func=wiggle,
            run_time=1.0
        )
        self.wait(1.0)
        # 3. Filling the Tube (5s)
        # "You must fill them to the exact same meniscus line..."
        # Target height matches the right tube height (tube_height - 0.5)
        target_height = tube_height - 0.5
        self.play(
            fill_tracker.animate.set_value(target_height),
            run_time=4.0,
            rate_func=linear
        )
        self.wait(1.0)
        # 4. Success and Text (4s)
        # "Match the mass."
        self.play(ReplacementTransform(red_x, green_check), run_time=1.0)
        self.play(Write(match_text), run_time=1.0)
        self.wait(2.0)
        # Cleanup (implicit end of scene)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 13.988
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
