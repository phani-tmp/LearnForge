
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("SLO 9: Why Scale? The Importan", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # 1. Setup: Visualizing the Softmax/Sigmoid curve where gradients matter
        # Using a sigmoid shape to represent the saturation problem in Softmax
        axes = Axes(
            x_range=[-6, 6, 2],
            y_range=[0, 1.2, 0.5],
            x_length=9,
            y_length=5,
            axis_config={"include_tip": True, "color": GREY},
        )
        # Define the curve function (Sigmoid)
        def sigmoid_func(x):
            return 1 / (1 + np.exp(-x))
        curve = axes.plot(sigmoid_func, color=BLUE, stroke_width=4)
        curve_label = Text("Softmax / Activation", font_size=24, color=BLUE).next_to(curve, UP)
        self.add(axes, curve, curve_label)
        # 2. Scenario: Large Dimension d_k leads to large values
        # Initial dot at a "healthy" variance
        x_start = 1.0
        dot = Dot(color=GREEN, radius=0.15)
        dot.move_to(axes.c2p(x_start, sigmoid_func(x_start)))
        # Label for the input value
        val_label = Text("Dot Product: 10", font_size=32).to_edge(UP)
        self.add(dot, val_label)
        self.wait(0.5)
        # Animation: Value explodes as dimension increases
        x_end = 5.5
        dot_end_pos = axes.c2p(x_end, sigmoid_func(x_end))
        large_val_label = Text("Dot Product: 500", font_size=32, color=RED).to_edge(UP)
        self.play(
            dot.animate.move_to(dot_end_pos).set_color(RED),
            Transform(val_label, large_val_label),
            run_time=1.5
        )
        # 3. The Problem: Vanishing Gradient
        # Show a flat tangent line at the saturated area
        tangent_line = Line(LEFT, RIGHT, color=RED, stroke_width=5).set_length(3)
        tangent_line.move_to(dot.get_center())
        grad_text = Text("Gradient \u2248 0 (Vanishing)", font_size=28, color=RED)
        grad_text.next_to(tangent_line, LEFT, buff=0.2)
        self.play(Create(tangent_line), Write(grad_text), run_time=1)
        self.wait(0.5)
        # 4. The Solution: Scaling
        # Show the scaling factor
        scale_factor = Text("Scale by 1 / \u221A(d_k)", font_size=40, color=YELLOW)
        scale_factor.move_to(UP * 2)
        self.play(FadeIn(scale_factor))
        # 5. Result: Return to healthy region
        # Move dot back to center
        x_scaled = 0.5
        dot_scaled_pos = axes.c2p(x_scaled, sigmoid_func(x_scaled))
        scaled_val_label = Text("Scaled Value: ~1", font_size=32, color=GREEN).to_edge(UP)
        # Steep tangent line
        steep_tangent = Line(DL, UR, color=GREEN, stroke_width=5).set_length(3)
        steep_tangent.move_to(dot_scaled_pos)
        # Rotate to approximate slope at x=0.5
        steep_tangent.rotate(20 * DEGREES) 
        healthy_grad_text = Text("Healthy Gradient", font_size=28, color=GREEN)
        healthy_grad_text.next_to(steep_tangent, RIGHT, buff=0.2).shift(DOWN * 0.5)
        self.play(
            FadeOut(tangent_line),
            FadeOut(grad_text),
            Transform(val_label, scaled_val_label),
            dot.animate.move_to(dot_scaled_pos).set_color(GREEN),
            run_time=1.5
        )
        self.play(
            Create(steep_tangent),
            Write(healthy_grad_text),
            run_time=1
        )
        self.wait(1)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
