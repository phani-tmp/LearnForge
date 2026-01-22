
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
        # --- ASSETS & SETUP ---
        # Helper to create a consistent test tube shape
        def create_test_tube(position):
            # Tube walls and bottom
            left_wall = Line(position + UP*1.5 + LEFT*0.6, position + DOWN*1.0 + LEFT*0.6, color=GREY_B, stroke_width=4)
            right_wall = Line(position + UP*1.5 + RIGHT*0.6, position + DOWN*1.0 + RIGHT*0.6, color=GREY_B, stroke_width=4)
            bottom_arc = Arc(radius=0.6, start_angle=PI, angle=PI, color=GREY_B, stroke_width=4).move_to(position + DOWN*1.0)
            # Surface reflection line (aesthetic detail)
            reflection = Line(position + UP*1.0 + LEFT*0.4, position + UP*0.5 + LEFT*0.4, color=WHITE, stroke_opacity=0.3)
            return VGroup(left_wall, right_wall, bottom_arc, reflection)
        # Helper to create liquid content
        def create_liquid(position, height_val):
            # Semi-circular bottom to match tube
            base = Arc(radius=0.55, start_angle=PI, angle=PI, color=TEAL, fill_opacity=0.7, stroke_width=0)
            base.move_to(position + DOWN*1.0)
            # Rectangular body of liquid
            rect = Rectangle(width=1.1, height=height_val, color=TEAL, fill_opacity=0.7, stroke_width=0)
            rect.next_to(base, UP, buff=0)
            return VGroup(base, rect), rect # Return group and the rect specifically for animation
        # Locations
        left_pos = LEFT * 2.5
        right_pos = RIGHT * 2.5
        # Instantiate Tubes
        left_tube = create_test_tube(left_pos)
        right_tube = create_test_tube(right_pos)
        # Instantiate Liquids
        # Right tube is full (Target state)
        right_liquid_group, _ = create_liquid(right_pos, 2.0)
        # Left tube is initially low (Error state)
        left_liquid_group, left_liquid_rect = create_liquid(left_pos, 0.6)
        # Status Indicators
        red_cross = VGroup(
            Line(UR, DL, color=RED, stroke_width=12),
            Line(UL, DR, color=RED, stroke_width=12)
        ).scale(0.8)
        green_check = VGroup(
            Line(LEFT, DOWN+RIGHT*0.5, color=GREEN, stroke_width=12),
            Line(DOWN+RIGHT*0.5, UP*2+RIGHT*1.5, color=GREEN, stroke_width=12)
        ).scale(0.5)
        # Labels
        text_unequal = Text("UNEQUAL WEIGHT", font="Arial", weight=BOLD, color=RED).to_edge(UP, buff=1.0)
        text_match = Text("MATCH THE MASS", font="Arial", weight=BOLD, color=GREEN).to_edge(UP, buff=1.0)
        # Meniscus Line (Dashed)
        meniscus_line = DashedLine(
            start=LEFT*4, end=RIGHT*4, color=YELLOW, dash_length=0.2
        ).move_to(right_liquid_group.get_top())
        text_meniscus = Text("Meniscus Line", font="Arial", font_size=24, color=YELLOW).next_to(meniscus_line, UP, buff=0.1)
        # --- ANIMATION SEQUENCE (approx 14.78s) ---
        # 1. Setup Scene (2.0s)
        self.play(
            Create(left_tube),
            Create(right_tube),
            run_time=1.0
        )
        self.play(
            FadeIn(left_liquid_group),
            FadeIn(right_liquid_group),
            run_time=1.0
        )
        # 2. Show Error State (3.0s)
        self.play(
            Create(red_cross),
            Write(text_unequal),
            run_time=0.8
        )
        # Narration: "Symmetry alone is not enough..."
        self.wait(2.2)
        # 3. Correction Animation (4.0s)
        # Fade out error
        self.play(
            FadeOut(red_cross),
            FadeOut(text_unequal),
            run_time=1.0
        )
        # Animate liquid filling up
        # We stretch the rectangle part upwards, anchored at the bottom
        self.play(
            left_liquid_rect.animate.stretch_to_fit_height(2.0, about_edge=DOWN),
            run_time=3.0,
            rate_func=linear
        )
        # 4. Verification (2.0s)
        # Show the meniscus line to prove equality
        self.play(
            Create(meniscus_line),
            Write(text_meniscus),
            run_time=1.0
        )
        self.wait(1.0)
        # 5. Success State (3.78s)
        self.play(
            FadeOut(meniscus_line),
            FadeOut(text_meniscus),
            Transform(red_cross, green_check), # Reuse object variable for transform slot (visual only)
            Write(text_match),
            run_time=1.0
        )
        # Emphasize the checkmark
        self.play(
            Indicate(green_check, color=GREEN_A, scale_factor=1.2),
            run_time=1.0
        )
        # Final hold to fill time
        self.wait(1.78)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 14.78
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
