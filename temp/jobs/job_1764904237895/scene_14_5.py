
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
try:
    from manim_chemistry import *
except ImportError:
    pass

class MyScene(MovingCameraScene):
    def construct(self):
        # NO HEADER - Handled by UI
        
        # Main Content
        # 1. Define Visual Elements
        # Clock Icon (Operation Time)
        clock_circle = Circle(radius=0.5, color=BLUE, stroke_width=4)
        clock_hand_v = Line(ORIGIN, UP * 0.35, color=BLUE, stroke_width=4)
        clock_hand_h = Line(ORIGIN, RIGHT * 0.25, color=BLUE, stroke_width=4)
        clock_icon = VGroup(clock_circle, clock_hand_v, clock_hand_h)
        clock_icon.move_to(LEFT * 3)
        clock_label = Text("Time", font_size=20, color=BLUE).next_to(clock_icon, DOWN)
        clock_group = VGroup(clock_icon, clock_label)
        # Scale Icon (Patient Weight)
        scale_base = Line(DOWN*0.4, UP*0.4, color=TEAL, stroke_width=4)
        scale_top = Line(LEFT*0.5, RIGHT*0.5, color=TEAL, stroke_width=4).shift(UP*0.4)
        scale_pan_l = Square(side_length=0.25, color=TEAL).move_to(scale_top.get_left() + DOWN*0.2)
        scale_pan_r = Square(side_length=0.25, color=TEAL).move_to(scale_top.get_right() + DOWN*0.2)
        scale_icon = VGroup(scale_base, scale_top, scale_pan_l, scale_pan_r)
        scale_icon.move_to(RIGHT * 3)
        scale_label = Text("Weight", font_size=20, color=TEAL).next_to(scale_icon, DOWN)
        scale_group = VGroup(scale_icon, scale_label)
        # Alert Shield (High Risk Flag)
        shield_shape = Polygon(
            [-0.5, 0.5, 0], [0.5, 0.5, 0], 
            [0.5, 0, 0], [0, -0.6, 0], [-0.5, 0, 0],
            color=RED, fill_opacity=0.2, stroke_width=4
        )
        shield_symbol = Text("!", font_size=60, color=RED).move_to(shield_shape.get_center() + UP*0.05)
        shield_group = VGroup(shield_shape, shield_symbol).move_to(ORIGIN)
        shield_text = Text("High Risk Flagged", font_size=24, color=RED).next_to(shield_group, DOWN)
        # Graph (Prediction Accuracy)
        axes = Axes(
            x_range=[0, 4, 1],
            y_range=[0, 100, 25],
            x_length=4,
            y_length=2.5,
            axis_config={"color": GREY, "stroke_width": 2},
            tips=False
        ).to_edge(DL, buff=1.0).shift(RIGHT*0.5)
        # Labels for graph
        y_label_text = Text("Accuracy", font_size=18, color=WHITE).next_to(axes.y_axis, UP)
        x_label_text = Text("Variables", font_size=18, color=WHITE).next_to(axes.x_axis, RIGHT)
        # The curve: Starts flat, then spikes up
        curve_points = [
            axes.c2p(0, 20),
            axes.c2p(1, 25),
            axes.c2p(2, 85), # The spike
            axes.c2p(3, 90),
            axes.c2p(4, 95),
        ]
        graph_curve = VMobject(color=YELLOW, stroke_width=4)
        graph_curve.set_points_smoothly(curve_points)
        # Preventative Care Checkmark
        # Manually constructing points to ensure clean lines
        check_start = ORIGIN
        check_mid = DR * 0.2 + RIGHT * 0.1
        check_end = UP * 0.6 + RIGHT * 0.6
        check_line1 = Line(check_start, check_mid, color=GREEN, stroke_width=6)
        check_line2 = Line(check_mid, check_end, color=GREEN, stroke_width=6)
        checkmark = VGroup(check_line1, check_line2).move_to(RIGHT * 3.5 + UP * 1)
        check_text = Text("Preventative Care\nInitiated", font_size=24, color=GREEN, line_spacing=1).next_to(checkmark, DOWN)
        check_group = VGroup(checkmark, check_text)
        # 2. Animation Sequence
        # Phase 1: Prioritize Variables (0s - 3s)
        # Narr: "By prioritizing these two variables..."
        self.play(
            FadeIn(clock_group, shift=RIGHT), 
            FadeIn(scale_group, shift=LEFT), 
            run_time=1.0
        )
        self.play(
            clock_group.animate.move_to(ORIGIN),
            scale_group.animate.move_to(ORIGIN),
            run_time=1.0
        )
        # Phase 2: Flag High Risk (3s - 5s)
        # Narr: "...the AI model can successfully flag high-risk patients immediately..."
        # Transform merged icons into the Shield
        self.play(
            ReplacementTransform(VGroup(clock_group, scale_group), shield_group),
            run_time=1.0
        )
        self.play(Write(shield_text), run_time=0.5)
        self.wait(0.5)
        # Phase 3: Graph Spike (5s - 8.5s)
        # Narr: "...after surgery..."
        # Move shield to corner to make space, show graph
        self.play(
            shield_group.animate.scale(0.6).to_edge(UL),
            FadeOut(shield_text),
            Create(axes),
            Write(y_label_text),
            Write(x_label_text),
            run_time=1.5
        )
        self.play(Create(graph_curve), run_time=2.0)
        # Phase 4: Preventative Care (8.5s - 12.6s)
        # Narr: "...allowing doctors to start preventative care before complications escalate."
        self.play(
            FadeIn(checkmark, shift=DOWN),
            Write(check_text),
            run_time=1.5
        )
        self.wait(3.6)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 12.596
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
