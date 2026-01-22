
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
        # SLO 1: The Biological Inspiration: From Biological Neurons to Artificial Nodes - Part 5
        # Visual Plan: Summation value moves to Activation Function box. Graph appears. Output y produced.
        # Setup objects
        # 1. Previous context: Summation Circle
        sum_circle = Circle(radius=0.8, color=BLUE).shift(LEFT * 4)
        sum_symbol = Text("∑", font_size=40, color=WHITE).move_to(sum_circle.get_center())
        sum_group = VGroup(sum_circle, sum_symbol)
        # 2. Activation Function Box
        act_box = Rectangle(width=3.0, height=2.0, color=TEAL).move_to(ORIGIN)
        act_label = Text("Activation Function", font_size=24, color=TEAL).next_to(act_box, UP)
        act_group = VGroup(act_box, act_label)
        # 3. Connection Line (Input)
        line_in = Line(start=sum_circle.get_right(), end=act_box.get_left(), color=GREY)
        # 4. Graph inside the box (Sigmoid representation)
        # Coordinate axes
        axis_x = Line(start=LEFT * 1.0, end=RIGHT * 1.0, color=WHITE).move_to(act_box.get_center())
        axis_y = Line(start=DOWN * 0.7, end=UP * 0.7, color=WHITE).move_to(act_box.get_center())
        # Sigmoid curve using CubicBezier for smooth S-shape
        # Start DL, End UR, Control points to create the S
        curve_start = axis_x.get_center() + LEFT * 0.8 + DOWN * 0.6
        curve_end = axis_x.get_center() + RIGHT * 0.8 + UP * 0.6
        curve = CubicBezier(
            curve_start,
            curve_start + RIGHT * 0.8, # Control point 1 (flat start)
            curve_end + LEFT * 0.8,    # Control point 2 (flat end)
            curve_end,
            color=YELLOW
        )
        graph_group = VGroup(axis_x, axis_y, curve)
        # 5. Output Line
        line_out = Line(start=act_box.get_right(), end=act_box.get_right() + RIGHT * 2.5, color=GREY)
        output_label = Text("Output (y)", font_size=24, color=WHITE).next_to(line_out, UP)
        output_group = VGroup(line_out, output_label)
        # 6. Moving Data Packets (Dots)
        data_dot_in = Dot(color=YELLOW).move_to(sum_circle.get_center())
        data_dot_out = Dot(color=YELLOW).move_to(act_box.get_center())
        # ANIMATION SEQUENCE (Total ~12.4s)
        # Context setup (1s)
        self.add(sum_group) 
        self.wait(1)
        # Narration: "Finally, representing the axon's firing decision..."
        # Action: Draw connection and box (2s)
        self.play(
            Create(line_in),
            FadeIn(act_group),
            run_time=2
        )
        # Narration: "...the weighted sum passes through an activation function."
        # Action: Data moves from sum to box (2s)
        self.play(
            MoveAlongPath(data_dot_in, line_in),
            run_time=1.5,
            rate_func=linear
        )
        self.play(FadeOut(data_dot_in), run_time=0.5)
        # Narration: "This mathematical gate decides the final output value..."
        # Action: Graph appears inside the box (3s)
        self.play(
            Create(axis_x),
            Create(axis_y),
            run_time=1
        )
        self.play(
            Create(curve),
            run_time=2
        )
        # Narration: "...passed to the next layer."
        # Action: Output line extends and value moves out (3.4s)
        self.play(
            Create(output_group),
            run_time=1.4
        )
        self.play(
            FadeIn(data_dot_out),
            run_time=0.5
        )
        self.play(
            MoveAlongPath(data_dot_out, line_out),
            run_time=1.5,
            rate_func=linear
        )
        # Final hold to match timing
        self.wait(0.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 12.404
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
