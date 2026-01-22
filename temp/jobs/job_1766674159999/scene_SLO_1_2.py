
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
        # Setup the coordinate system (2D Graph)
        plane = NumberPlane(
            x_range=[-7, 7, 1],
            y_range=[-4, 4, 1],
            background_line_style={
                "stroke_color": TEAL,
                "stroke_width": 2,
                "stroke_opacity": 0.3
            },
            axis_config={"include_numbers": False} # Clean look
        )
        # Define the vector coordinates visually (3, 2)
        # This represents a point in space
        vector_end_point = plane.coords_to_point(3, 2)
        origin_point = plane.coords_to_point(0, 0)
        # Create the visual elements: Arrow and Dot
        vector_arrow = Arrow(origin_point, vector_end_point, buff=0, color=YELLOW, stroke_width=4)
        vector_dot = Dot(point=vector_end_point, color=RED, radius=0.1)
        # Create the text representation (Python list)
        # Visual Plan asks for '[x, y, z]' appearing next to the point
        # We use Text() as Text is forbidden.
        list_label = Text("[x, y, z]", font_size=36, color=WHITE)
        list_label.next_to(vector_dot, UR, buff=0.2)
        # Group for cleaner animation handling
        vector_group = VGroup(vector_arrow, vector_dot)
        # Animation Sequence (Total approx 10.436s)
        # 1. Draw the graph (Space)
        # Narration context: "We start with vectors."
        self.play(Create(plane), run_time=2.0)
        self.wait(0.5)
        # 2. Draw the vector and point
        self.play(
            GrowArrow(vector_arrow),
            FadeIn(vector_dot),
            run_time=1.5
        )
        # 3. Write the Python list definition
        # Narration context: "Instead of using external libraries, we define vectors simply as lists of numbers..."
        self.play(Write(list_label), run_time=1.5)
        self.wait(0.5)
        # 4. Highlight the connection between the geometric point and the list
        # Narration context: "...representing points in a finite-dimensional space."
        self.play(
            Indicate(vector_dot, color=RED, scale_factor=1.5),
            Indicate(list_label, color=YELLOW, scale_factor=1.2),
            run_time=2.0
        )
        # 5. Hold the scene to match timing
        self.wait(2.436)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 10.436
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
