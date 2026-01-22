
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
        # Header setup
        header = Text("SLO 9: The Role of the Scaling", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Helper functions for the geometric curve logic
        def sigmoid(x):
            return 1.0 / (1.0 + np.exp(-x))
        def sigmoid_prime(x):
            s = sigmoid(x)
            return s * (1.0 - s)
        # 1. SETUP VISUALS
        # Coordinate system for the Softmax/Sigmoid curve
        axes = Axes(
            x_range=[-12, 12, 2],
            y_range=[-0.1, 1.1, 0.5],
            x_length=12,
            y_length=6,
            axis_config={"color": GREY, "stroke_width": 2},
            tips=False
        )
        # The Softmax Curve
        curve = axes.plot(sigmoid, color=BLUE, stroke_width=5)
        curve_label = Text("Softmax", font_size=24, color=BLUE).next_to(curve, UP, buff=0.1)
        # X-Axis Number Line (visualizing the dot product space)
        axis_line = NumberLine(
            x_range=[-12, 12, 2],
            length=12,
            color=GREY,
            include_ticks=True,
            tick_size=0.1
        ).move_to(axes.c2p(0, 0))
        # Dimension Counter Text (Top Left)
        dim_val = ValueTracker(64)
        dim_text = Text("Dimension: 64", font_size=32, color=WHITE).to_corner(UL)
        dim_text.add_updater(lambda m: m.become(
            Text(f"Dimension: {int(dim_val.get_value())}", font_size=32, color=WHITE).to_corner(UL)
        ))
        # Scaling Factor Graphic (Manual construction to avoid Text)
        scale_group = VGroup()
        num = Text("1", font_size=36, color=YELLOW)
        # Fix: Line does not accept 'length' in __init__. We use set_length() instead.
        div_line = Line(start=LEFT, end=RIGHT, color=YELLOW).set_length(1.2)
        den = Text("sqrt(d)", font_size=36, color=YELLOW)
        scale_group.add(num, div_line, den).arrange(DOWN, buff=0.1)
        scale_group.next_to(dim_text, DOWN, buff=0.5)
        # 2. DYNAMIC OBJECTS (Dots, Projections, Tangents)
        # Base positions represent a normal distribution of dot products
        base_positions = np.array([-0.7, -0.3, 0.1, 0.4, 0.8])
        # 'spread_val' controls the variance (width) of the distribution
        spread_val = ValueTracker(2.0)
        dots = VGroup()
        projections = VGroup()
        tangents = VGroup()
        # Initialize the geometric elements
        for _ in range(5):
            dot = Circle(radius=0.12, color=YELLOW, fill_opacity=1, stroke_width=0)
            proj = Line(color=WHITE, stroke_opacity=0.3, stroke_width=2)
            tan = Line(color=GREEN, stroke_width=4)
            dots.add(dot)
            projections.add(proj)
            tangents.add(tan)
        # Master Updater Function
        def update_scene(mob):
            s = spread_val.get_value()
            for i, base in enumerate(base_positions):
                # Calculate current x position based on spread
                x_coord = base * s
                # 1. Update Dot Position on NumberLine
                dot_pos = axes.c2p(x_coord, 0)
                dots[i].move_to(dot_pos)
                # 2. Update Vertical Projection Line
                y_val = sigmoid(x_coord)
                curve_point = axes.c2p(x_coord, y_val)
                projections[i].put_start_and_end_on(dot_pos, curve_point)
                # 3. Update Tangent Line on Curve
                slope = sigmoid_prime(x_coord)
                # Calculate start/end points for tangent segment in plot coordinates
                # then convert to scene coordinates for correct angle
                p_left = axes.c2p(x_coord - 0.8, y_val - slope * 0.8)
                p_right = axes.c2p(x_coord + 0.8, y_val + slope * 0.8)
                tangents[i].put_start_and_end_on(p_left, p_right)
                # Color Logic: Red if gradient vanishes (flat), Green if stable (steep)
                if slope < 0.02:
                    tangents[i].set_color(RED)
                else:
                    tangents[i].set_color(GREEN)
        # Attach updater to the dots group to drive the animation
        dots.add_updater(update_scene)
        # 3. ANIMATION SEQUENCE
        self.add(axes, axis_line, curve, curve_label, dim_text)
        self.add(projections, dots, tangents)
        # Phase 1: Expansion (6s)
        self.play(
            dim_val.animate.set_value(512),
            spread_val.animate.set_value(16.0),
            run_time=6.0,
            rate_func=linear
        )
        # Phase 2: The Problem (2s)
        warning = Text("Gradients -> 0", font_size=40, color=RED).move_to(axes.c2p(0, 0.5))
        self.play(Write(warning), run_time=1.0)
        self.wait(1.0)
        # Phase 3: The Fix (5s)
        self.play(
            FadeOut(warning),
            FadeIn(scale_group, shift=RIGHT),
            run_time=1.0
        )
        # Compress spread back to a stable range (approx 3.0)
        self.play(
            spread_val.animate.set_value(3.0),
            scale_group.animate.set_color(GREEN).scale(1.1),
            run_time=4.0,
            rate_func=smooth
        )
        # Phase 4: Stability (4.128s)
        stable_lbl = Text("Stable Flow", font_size=40, color=GREEN).move_to(axes.c2p(0, 0.8))
        self.play(Write(stable_lbl), run_time=1.0)
        # Zoom camera to center to emphasize the active region
        self.play(
            self.camera.frame.animate.scale(0.7).move_to(axes.c2p(0, 0.5)),
            run_time=3.0
        )
        self.wait(0.128)
        
        # Dynamic Duration Hold
        # We wait for the specific audio duration passed by the engine
        self.wait(17.128)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
