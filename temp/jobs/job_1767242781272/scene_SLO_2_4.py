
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
                # 1. Setup Scene & Assets
        # -----------------------
        # Portrait / Label for Descartes
        descartes_box = Rectangle(width=3, height=4, color=WHITE).to_corner(UL).scale(0.6)
        descartes_text = Text("René Descartes", font_size=24).next_to(descartes_box, DOWN, buff=0.2)
        descartes_group = VGroup(descartes_box, descartes_text)
        # Placeholder for portrait image
        portrait_placeholder = Text("Portrait", font_size=20, color=GREY).move_to(descartes_box)
        descartes_group.add(portrait_placeholder)
        # Main Title
        title = Text("The Method of Normals", font_size=36, color=GOLD).to_corner(UR)
        # Axes
        # Shift axes to allow space for the circle center at x=6
        axes = Axes(
            x_range=[-2, 8, 1],
            y_range=[-2, 6, 1],
            x_length=8,
            y_length=6,
            axis_config={"color": GREY}
        ).shift(DOWN * 0.5 + RIGHT * 0.5)
        labels = axes.get_axis_labels(x_label="x", y_label="y")
        # The Curve: y = 0.5 * x^2
        curve = axes.plot(lambda x: 0.5 * x**2, color=BLUE, x_range=[-2, 3.5])
        curve_label = MathTex(r"y = \frac{1}{2}x^2", color=BLUE).next_to(curve, UP, buff=0.1).shift(LEFT*2)
        # Geometry Setup for Tangency at P(2, 2)
        # f'(x) = x -> f'(2) = 2. Normal slope = -1/2.
        # Normal line: y - 2 = -0.5(x - 2) => y = -0.5x + 3
        # x-intercept (Center of circle): 0 = -0.5x + 3 => x = 6. C(6, 0).
        tx_val = 2
        ty_val = 0.5 * tx_val**2
        cx_val = 6
        cy_val = 0
        point_P_coords = axes.c2p(tx_val, ty_val)
        point_C_coords = axes.c2p(cx_val, cy_val)
        # Calculate radius in Manim units
        target_radius = np.linalg.norm(point_P_coords - point_C_coords)
        # Elements
        center_dot = Dot(point_C_coords, color=YELLOW)
        center_label = MathTex("C", color=YELLOW).next_to(center_dot, DOWN)
        tangent_point_dot = Dot(point_P_coords, color=WHITE).scale(0.8)
        # ValueTracker for circle radius
        r_tracker = ValueTracker(0)
        # The Circle
        # We use always_redraw to update the circle geometry based on the tracker
        circle = always_redraw(lambda: Circle(
            radius=r_tracker.get_value(),
            color=GREEN,
            stroke_width=2
        ).move_to(point_C_coords))
        # Normal Line (Radius)
        normal_line = Line(point_C_coords, point_P_coords, color=GREEN_B, stroke_opacity=0.7)
        normal_text = MathTex(r"\text{Normal}", font_size=24, color=GREEN_B).next_to(normal_line, RIGHT, buff=-1).shift(DOWN*0.3)
        # Tangent Line
        # Slope is 2. Angle = arctan(2).
        tangent_angle = np.arctan(2)
        tangent_line_len = 4
        tangent_line = Line(
            start=point_P_coords - np.array([np.cos(tangent_angle), np.sin(tangent_angle), 0]) * (tangent_line_len/2),
            end=point_P_coords + np.array([np.cos(tangent_angle), np.sin(tangent_angle), 0]) * (tangent_line_len/2),
            color=RED
        )
        tangent_text = MathTex(r"\text{Tangent}", font_size=24, color=RED).next_to(tangent_line, UL, buff=0.1)
        # 2. Animation Sequence (Total ~12s)
        # ----------------------------------
        # 0s - 4s: Intro Descartes and Setup ("Meanwhile, René Descartes...")
        self.play(
            FadeIn(descartes_group, shift=RIGHT),
            Write(title),
            run_time=2,
            rate_func=smooth
        )
        self.play(
            Create(axes),
            Create(labels),
            Create(curve),
            Write(curve_label),
            run_time=2,
            rate_func=smooth
        )
        # 4s - 7s: Method of Normals setup ("Instead of small increments...")
        self.play(
            FadeIn(center_dot, scale=0.5),
            Write(center_label),
            run_time=1
        )
        # Grow circle ("finding a circle that touched the curve...")
        self.add(circle)
        self.play(
            r_tracker.animate.set_value(target_radius),
            run_time=3,
            rate_func=linear # Linear expansion as described
        )
        # 7s - 12s: Tangency and Definition ("...at exactly one unique point to define the tangent.")
        # Highlight intersection
        self.play(
            FadeIn(tangent_point_dot, scale=1.5),
            circle.animate.set_stroke(color=YELLOW, width=4), # Highlight the "touch"
            run_time=1
        )
        # Show Normal and Tangent construction
        self.play(
            Create(normal_line),
            Write(normal_text),
            run_time=1.5
        )
        self.play(
            Create(tangent_line),
            Write(tangent_text),
            run_time=1.5
        )
        # Brief pause to fill time to ~12.116s
        self.wait(0.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 12.116
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
