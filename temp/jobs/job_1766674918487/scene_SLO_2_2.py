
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
        # Setup 3D Axes and Vector
        # We use a VGroup and rotate it to simulate 3D perspective in a standard Scene
        axes = ThreeDAxes(
            x_range=[-1, 4], y_range=[-1, 4], z_range=[-1, 4],
            x_length=5, y_length=5, z_length=5
        ).set_color(GREY)
        # Vector coordinates (3, 2, 2)
        v_coords = axes.c2p(3, 2, 2)
        origin = axes.c2p(0, 0, 0)
        vector = Arrow(start=origin, end=v_coords, buff=0, color=YELLOW, stroke_width=5)
        vec_label = Text("v", font_size=24, color=YELLOW).next_to(vector, UP, buff=0.1)
        # Group 3D elements and rotate for isometric view
        scene_group = VGroup(axes, vector, vec_label)
        scene_group.rotate(20 * DEGREES, axis=RIGHT).rotate(60 * DEGREES, axis=UP)
        scene_group.shift(DOWN * 0.5)
        # Animation 1: Show 3D Space and Vector (3.0s total)
        self.play(Create(axes), run_time=1.5)
        self.play(GrowArrow(vector), Write(vec_label), run_time=1.5)
        self.wait(0.5)
        # Animation 2: Show Dot Product Formula (2.5s total)
        # Formula: "v · v = x² + y² + z²"
        txt_dot = Text("v · v =", font_size=42, color=BLUE).to_corner(UL).shift(RIGHT * 0.5 + DOWN * 0.5)
        txt_sum = Text("x² + y² + z²", font_size=42, color=WHITE).next_to(txt_dot, RIGHT)
        self.play(Write(txt_dot), Write(txt_sum), run_time=2)
        self.wait(0.5)
        # Animation 3: Transform to Magnitude (2.0s total)
        # Target: "|v| = √(x² + y² + z²)"
        # Prepare destination elements
        txt_mag = Text("|v| =", font_size=42, color=BLUE).move_to(txt_dot.get_center())
        radical = Text("√", font_size=56, color=WHITE).next_to(txt_mag, RIGHT, buff=0.1).shift(DOWN * 0.05)
        # Calculate where the sum needs to move to be under the radical bar
        target_sum_pos = radical.get_right() + RIGHT * 0.1 + UP * 0.1 # Slight adjustment for alignment
        # We will animate txt_sum moving to this spot, so we calculate the bar based on this spot
        # Estimate width of sum text
        sum_width = txt_sum.width
        bar_start = radical.get_top() + RIGHT * 0.1 + DOWN * 0.15
        bar_end = bar_start + RIGHT * (sum_width + 0.2)
        bar = Line(start=bar_start, end=bar_end, color=WHITE, stroke_width=3)
        self.play(
            ReplacementTransform(txt_dot, txt_mag),
            txt_sum.animate.next_to(radical, RIGHT, buff=0.1).align_to(radical, DOWN),
            FadeIn(radical),
            Create(bar),
            run_time=2
        )
        # Animation 4: Highlight Magnitude (Length) (1.5s total)
        # Highlight vector and show label
        mag_label = Text("Magnitude", font_size=32, color=RED).next_to(scene_group, DOWN, buff=0.5)
        self.play(
            vector.animate.set_color(RED),
            FadeIn(mag_label),
            run_time=1.5
        )
        # Final Wait to fill time (approx 3.2s remaining to reach ~12.7s)
        self.wait(3.192)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 12.692
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
