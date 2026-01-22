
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
        # 1. Setup the coordinate system (Axes)
        # Range [-10, 10] to allow "massive" inputs to be shown moving to the edge
        # Removed .add_coordinates() to avoid LaTeX compilation error
        # Changed color to WHITE to strict color rules
        ax = Axes(
            x_range=[-10, 10, 2],
            y_range=[0, 1.2, 0.5],
            x_length=10,
            y_length=6,
            axis_config={"include_tip": True, "color": WHITE},
        )
        # Manually add coordinates using Text to avoid LaTeX
        x_nums = VGroup()
        for x_val in [-10, -5, 0, 5, 10]:
            t = Text(str(x_val), font_size=16, color=WHITE).next_to(ax.c2p(x_val, 0), DOWN)
            x_nums.add(t)
        y_nums = VGroup()
        for y_val in [0.5, 1.0]:
            t = Text(str(y_val), font_size=16, color=WHITE).next_to(ax.c2p(0, y_val), LEFT)
            y_nums.add(t)
        # Labels for axes (Text only, no LaTeX)
        x_label = Text("Input Value", font_size=24, color=WHITE).next_to(ax.x_axis, DOWN, buff=0.5)
        y_label = Text("Softmax Output", font_size=24, color=WHITE).next_to(ax.y_axis, UP, buff=0.2)
        # 2. Define the S-Curve (Sigmoid function representing Softmax behavior on a logit)
        # f(x) = 1 / (1 + e^-x)
        sigmoid_curve = ax.plot(lambda x: 1 / (1 + np.exp(-x)), color=BLUE, stroke_width=4)
        # 3. Setup the Moving Data Point and Projections
        # ValueTracker controls the x-position (input)
        input_tracker = ValueTracker(0)
        # The dot follows the curve based on the tracker
        dot = always_redraw(lambda: Dot(
            point=ax.c2p(
                input_tracker.get_value(),
                1 / (1 + np.exp(-input_tracker.get_value()))
            ),
            color=YELLOW,
            radius=0.12
        ))
        # Dashed lines to show mapping from X to Y
        # Changed color to YELLOW to follow strict color rules
        h_line = always_redraw(lambda: ax.get_horizontal_line(dot.get_center(), line_config={"dashed_ratio": 0.5, "color": YELLOW}))
        v_line = always_redraw(lambda: ax.get_vertical_line(dot.get_center(), line_config={"dashed_ratio": 0.5, "color": YELLOW}))
        # Label for the Y-value (Output)
        value_label = always_redraw(lambda: Text(
            f"{1 / (1 + np.exp(-input_tracker.get_value())):.2f}",
            font_size=20,
            color=YELLOW
        ).next_to(h_line, LEFT, buff=0.1))
        # 4. Highlight for the "Extreme Edge" (The flat tail)
        # A rectangle highlighting the saturation zone at y=1, x > 5
        saturation_rect = Rectangle(
            width=4, height=1, color=RED, fill_opacity=0.2, stroke_width=0
        ).move_to(ax.c2p(8, 1))
        saturation_text = Text("Extreme Edge (1.0)", font_size=24, color=RED).next_to(saturation_rect, DOWN)
        # ---------------------------------------------------------
        # ANIMATION SEQUENCE (Total ~12.5s)
        # ---------------------------------------------------------
        # 0s - 3s: Draw graph and curve
        self.play(Create(ax), Write(x_nums), Write(y_nums), Write(x_label), Write(y_label), run_time=1.5)
        self.play(Create(sigmoid_curve), run_time=1.5)
        # 3s - 4s: Appear dot at center (Input = 0, Output = 0.5)
        self.play(
            FadeIn(dot),
            Create(h_line),
            Create(v_line),
            Write(value_label),
            run_time=1.0
        )
        # 4s - 9s: The "Massive Value" movement
        # Animate the input growing rapidly from 0 to 9 (massive input)
        # The output gets squashed to 1.0
        self.play(
            input_tracker.animate.set_value(9),
            run_time=5.0,
            rate_func=linear # Constant speed to show the "push"
        )
        # 9s - 12.572s: Highlight the saturation/ceiling
        # Show that despite input growing, output is stuck at 1
        self.play(
            FadeIn(saturation_rect),
            Write(saturation_text),
            dot.animate.scale(1.5), # Pulse the dot to show it's stuck
            run_time=2.0
        )
        # Hold final frame
        self.wait(1.572)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 12.572
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
