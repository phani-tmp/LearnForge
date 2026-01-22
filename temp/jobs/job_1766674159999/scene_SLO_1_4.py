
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
        
        # --- PREMIUM STYLE CONFIG ---
        self.camera.background_color = "#0f172a" # Dark Slate (SaaS Look)
        Text.set_default(font="Arial", color=WHITE) # Sans-Serif Default
        
        # Style Constants (Available to AI)
        PRIMARY = "#3b82f6"   # Vibrant Blue
        SECONDARY = "#10b981" # Emerald Green
        ACCENT = "#8b5cf6"    # Violet
        TEXT_COLOR = "#f8fafc" # Off-white

        
        # Main Content
        # Setup the coordinate plane with a subtle grid
        # Replaced GREY with WHITE (with opacity) to strictly follow color rules
        plane = NumberPlane(
            x_range=[-4, 4, 1],
            y_range=[-3, 3, 1],
            background_line_style={
                "stroke_color": WHITE,
                "stroke_width": 1,
                "stroke_opacity": 0.3
            }
        )
        # Define two distinct points: (-2, -1) and (2, 2)
        # These coordinates form a 3-4-5 triangle for a clean integer distance of 5
        p1_loc = plane.c2p(-2, -1)
        p2_loc = plane.c2p(2, 2)
        point_1 = Dot(point=p1_loc, color=BLUE, radius=0.12)
        point_2 = Dot(point=p2_loc, color=GREEN, radius=0.12)
        points_group = VGroup(point_1, point_2)
        # Create a dashed line connecting the points
        dist_line = DashedLine(
            start=p1_loc,
            end=p2_loc,
            color=YELLOW,
            dash_length=0.2
        )
        # Create the initial 'Distance' label
        # Position it slightly offset from the midpoint of the line
        midpoint = dist_line.get_center()
        label_offset = 0.5 * UP + 0.5 * LEFT
        dist_label = Text("Distance", font_size=24, color=WHITE).move_to(midpoint + label_offset)
        # Create the explanatory text and the final numerical value
        # Replaced TEAL with BLUE to strictly follow color rules
        concept_text = Text("Sum of Squared Differences", font_size=36, color=BLUE)
        concept_text.to_edge(UP, buff=1.0)
        final_val = Text("5.0", font_size=40, color=YELLOW)
        final_val.move_to(dist_label.get_center())
        # --- Animation Sequence ---
        # 1. Establish the graph environment (1.5s)
        self.play(Create(plane), run_time=1.5)
        # 2. Reveal the data points (1.0s)
        self.play(FadeIn(points_group), run_time=1.0)
        # 3. Draw the connection and label (2.0s)
        self.play(
            Create(dist_line),
            Write(dist_label),
            run_time=2.0
        )
        # 4. Flash the mathematical concept (2.7s)
        self.play(Write(concept_text), run_time=1.5)
        self.wait(1.2)
        # 5. Transform concept into the calculated value (3.0s total with wait)
        self.play(
            ReplacementTransform(concept_text, final_val),
            FadeOut(dist_label),
            run_time=2.0
        )
        # Final pause to complete the scene duration
        self.wait(1.0)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 10.196
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
