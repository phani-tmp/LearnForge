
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
        # Scene 1: The AI Architect: From Quant Analyst to Founder - Part 1
        # Duration: ~15.5 seconds
        # 1. RESUME ANIMATION (0s - 3s)
        # Create the resume document
        paper = Rectangle(width=5, height=7, color=GREY_B, fill_color=WHITE, fill_opacity=1)
        name_text = Text("PHANINDRA TUPAKULA", font_size=24, color=BLACK, weight="BOLD")
        name_text.move_to(paper.get_top() + DOWN * 1)
        # Create dummy text lines for the resume body
        lines = VGroup()
        for i in range(8):
            line_width = 3.5 if i % 2 == 0 else 2.5
            line = Line(LEFT, RIGHT, color=GREY_C, stroke_width=4).set_width(line_width)
            lines.add(line)
        lines.arrange(DOWN, buff=0.4)
        lines.next_to(name_text, DOWN, buff=0.8)
        resume_group = VGroup(paper, name_text, lines)
        resume_group.to_edge(LEFT)
        # Animation: Slide in and Zoom
        self.play(
            resume_group.animate.move_to(ORIGIN),
            run_time=1.5,
            rate_func=smooth
        )
        self.wait(0.5)
        # Zoom into the name, fading out the rest
        self.play(
            resume_group.animate.scale(2.5),
            FadeOut(paper),
            FadeOut(lines),
            run_time=1.5
        )
        # 2. MORPH TO GRAPH (3s - 6s)
        # Create the graph elements
        # Axes
        origin_point = DL * 2 + LEFT
        x_axis = Line(start=origin_point, end=origin_point + RIGHT * 7, color=WHITE, stroke_width=2)
        y_axis = Line(start=origin_point, end=origin_point + UP * 5, color=WHITE, stroke_width=2)
        axes_group = VGroup(x_axis, y_axis)
        # The Market Data (Jagged Line)
        # Simulating a volatile market that trends upwards
        points = [
            origin_point,
            origin_point + RIGHT * 1 + UP * 0.5,
            origin_point + RIGHT * 2 + UP * 0.2, # Dip
            origin_point + RIGHT * 3 + UP * 1.5,
            origin_point + RIGHT * 4 + UP * 1.2, # Dip
            origin_point + RIGHT * 5 + UP * 2.5,
            origin_point + RIGHT * 6 + UP * 3.5,
        ]
        market_line = VMobject().set_points_as_corners(points).set_color(BLUE)
        # The ARIMA Model (Smooth Curve Overlay)
        arima_curve = VMobject().set_points_smoothly(points).set_color(YELLOW).set_stroke(opacity=0.5)
        # Transform Name to Market Line
        self.play(
            ReplacementTransform(name_text, market_line),
            Create(axes_group),
            run_time=2
        )
        self.play(Create(arima_curve), run_time=1.5)
        # 3. RESULTS & OVERLAYS (6s - 11s)
        # Green Arrow for returns
        start_arrow = points[-2]
        end_arrow = points[-1] + UP * 1
        success_arrow = Arrow(start=start_arrow, end=end_arrow, color=GREEN, buff=0)
        # Text Labels
        role_text = Text("Quant Analyst", font_size=36, color=BLUE).to_edge(UL)
        return_text = Text("+20% Returns", font_size=36, color=GREEN).next_to(success_arrow, UP)
        self.play(
            GrowArrow(success_arrow),
            Write(role_text),
            run_time=1
        )
        self.play(
            FadeIn(return_text, shift=UP),
            market_line.animate.set_color(GREEN), # Market turns green on success
            run_time=1.5
        )
        self.wait(1.5)
        # 4. CALENDAR CUT (11s - 15.5s)
        # Clear previous scene elements
        self.play(
            FadeOut(VGroup(market_line, arima_curve, axes_group, success_arrow, role_text, return_text)),
            run_time=0.5
        )
        # Build Calendar Icon
        cal_body = Rectangle(width=4, height=4, color=WHITE, fill_color=WHITE, fill_opacity=0.1)
        cal_header = Rectangle(width=4, height=1, color=RED, fill_color=RED, fill_opacity=1)
        cal_header.align_to(cal_body, UP)
        cal_group = VGroup(cal_body, cal_header)
        # Calendar Text
        month_start = Text("Jan 2024", font_size=48).move_to(cal_body.get_center())
        month_end = Text("Jul 2024", font_size=48).move_to(cal_body.get_center())
        arrow_indicator = Text("➔", font_size=40).next_to(month_start, DOWN)
        calendar_visual = VGroup(cal_group, month_start)
        self.play(FadeIn(calendar_visual, scale=0.5), run_time=0.5)
        # Animate dates
        self.play(
            Transform(month_start, month_end),
            run_time=2
        )
        self.wait(2)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 15.524
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
