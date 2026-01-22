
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
        # Scene 1: Vector Representation and Basic Arithmetic - Part 1
        # Setup Title
        title = Text("Linear Algebra: Foundation of Data Science", font_size=36)
        title.to_edge(UP)
        # --- Section 1: Abstract Representation (3D Space) ---
        # Create 3D Axes (Rotated for isometric view within 2D scene)
        axes = ThreeDAxes(
            x_range=[-1, 5], 
            y_range=[-1, 5], 
            z_range=[-1, 5], 
            x_length=5, 
            y_length=5, 
            z_length=5
        )
        # Manually rotate axes object to simulate camera angle
        axes.rotate(30 * DEGREES, axis=RIGHT)
        axes.rotate(-45 * DEGREES, axis=UP)
        # Create the abstract vector (Point + Line)
        # Coordinates representing a data point (scaled for visual)
        vec_coords = axes.c2p(3, 2, 4)
        origin_point = axes.c2p(0, 0, 0)
        vec_line = Line(start=origin_point, end=vec_coords, color=YELLOW, stroke_width=4)
        vec_dot = Dot(point=vec_coords, color=YELLOW, radius=0.15)
        vector_group = VGroup(vec_line, vec_dot)
        # Label for Abstract
        label_abstract = Text("Abstract: Addable Object", font_size=24, color=BLUE)
        label_abstract.to_corner(UL)
        # --- Section 2: Concrete Representation (List of Numbers) ---
        # Create the data list visualization [Height, Weight, Age]
        val_1 = Text("180", font_size=32)
        val_2 = Text("75", font_size=32)
        val_3 = Text("25", font_size=32)
        # Arrange numbers vertically
        values_col = VGroup(val_1, val_2, val_3).arrange(DOWN, buff=0.6)
        # Create Brackets
        bracket_l = Text("[", font_size=100).next_to(values_col, LEFT, buff=0.1)
        bracket_r = Text("]", font_size=100).next_to(values_col, RIGHT, buff=0.1)
        # Group the vector list
        list_vector = VGroup(bracket_l, values_col, bracket_r).move_to(ORIGIN)
        # Context labels (Height, Weight, Age)
        lbl_height = Text("Height (cm)", font_size=24, color=GREY).next_to(val_1, RIGHT, buff=1)
        lbl_weight = Text("Weight (kg)", font_size=24, color=GREY).next_to(val_2, RIGHT, buff=1)
        lbl_age = Text("Age (yrs)", font_size=24, color=GREY).next_to(val_3, RIGHT, buff=1)
        context_labels = VGroup(lbl_height, lbl_weight, lbl_age)
        # Label for Concrete
        label_concrete = Text("Concrete: List of Numbers", font_size=24, color=GREEN)
        label_concrete.to_corner(UR)
        # --- Animation Sequence ---
        # 1. Intro (0s - 2s)
        self.play(Write(title), run_time=1.5)
        self.wait(0.5)
        # 2. Show Abstract Vector (2s - 6s)
        self.play(
            Create(axes),
            run_time=1.5
        )
        self.play(
            Create(vector_group),
            FadeIn(label_abstract),
            run_time=1.5
        )
        self.wait(1.0)
        # 3. Transform to Concrete List (6s - 10s)
        # Fade out axes and abstract label, transform vector to list
        self.play(
            FadeOut(axes),
            FadeOut(label_abstract),
            ReplacementTransform(vector_group, list_vector),
            FadeIn(label_concrete),
            run_time=2.5
        )
        self.wait(0.5)
        # 4. Reveal Meaning (10s - 14.3s)
        self.play(
            Write(context_labels),
            run_time=2.0
        )
        self.wait(3.324)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 14.324
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
