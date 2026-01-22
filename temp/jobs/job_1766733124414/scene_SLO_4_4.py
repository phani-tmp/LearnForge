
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
                # SCENE 4: Balancing the Load - Auxiliary-Loss-Free Strategy
        # 1. SETUP: Title and High-Tech Control Panel
        # ---------------------------------------------------------
        title_text = MathTex(r"\text{Auxiliary-Loss-Free Load Balancing}", font_size=42)
        title_text.to_edge(UP)
        # Create a stylized "Control Panel" representing the router
        panel_bg = RoundedRectangle(corner_radius=0.2, height=3, width=5, color=GREY_D, fill_opacity=0.8)
        panel_border = RoundedRectangle(corner_radius=0.2, height=3, width=5, color=TEAL)
        # Visualizing "Bias" sliders inside the panel
        slider_lines = VGroup(*[
            Line(start=LEFT, end=RIGHT, color=WHITE).set_opacity(0.5).move_to(panel_bg.get_center() + UP*0.5 + DOWN*i*0.5)
            for i in range(3)
        ])
        knobs = VGroup(*[
            Dot(color=YELLOW).move_to(line.get_center())
            for line in slider_lines
        ])
        control_panel = VGroup(panel_bg, panel_border, slider_lines, knobs)
        # 2. ANIMATION: Intro & Bias Adjustment
        # ---------------------------------------------------------
        # Assuming previous scene had a referee, we fade in the new concepts
        self.play(
            Write(title_text),
            FadeIn(control_panel, shift=UP),
            run_time=1.5
        )
        # Text explaining the math concept
        math_explanation = MathTex(
            r"\text{Score}_i = \text{Affinity}_i + \text{Bias}_i",
            color=BLUE_B
        ).next_to(control_panel, DOWN)
        self.play(Write(math_explanation), run_time=1.5)
        # Animate the "Bias" knobs moving to balance load
        self.play(
            knobs[0].animate.shift(RIGHT * 0.8),
            knobs[1].animate.shift(LEFT * 0.5),
            knobs[2].animate.shift(RIGHT * 0.2),
            rate_func=linear,
            run_time=1.5
        )
        self.wait(0.5)
        # 3. TRANSITION: The Traffic Metaphor
        # ---------------------------------------------------------
        # Transform the abstract panel into a concrete map
        # Road 1 (Top - Busy)
        road_top = Line(LEFT*5, RIGHT*5, stroke_width=10, color=GREY).shift(UP*0.5)
        road_top_label = MathTex(r"\text{Expert A (Busy)}", font_size=24).next_to(road_top, UP)
        # Road 2 (Bottom - Free)
        road_bottom = Line(LEFT*5, RIGHT*5, stroke_width=10, color=GREY).shift(DOWN*1.5)
        road_bottom_label = MathTex(r"\text{Expert B (Free)}", font_size=24).next_to(road_bottom, DOWN)
        traffic_map = VGroup(road_top, road_bottom, road_top_label, road_bottom_label)
        self.play(
            FadeOut(control_panel),
            FadeOut(math_explanation),
            ReplacementTransform(slider_lines, traffic_map), # Visual bridge
            run_time=1.5
        )
        # 4. ANIMATION: Congestion and Rerouting
        # ---------------------------------------------------------
        # Create cars (Dots) on the top road
        cars_top = VGroup(*[Dot(color=WHITE).move_to(road_top.get_start() + RIGHT*i*0.8) for i in range(6)])
        self.play(FadeIn(cars_top), run_time=0.5)
        # Congestion Event: Top road turns RED, cars bunch up
        self.play(
            road_top.animate.set_color(RED),
            cars_top.animate.arrange(RIGHT, buff=0.1).move_to(road_top.get_center()),
            run_time=1.5
        )
        warning_icon = MathTex(r"!", color=RED, font_size=60).next_to(road_top, RIGHT)
        self.play(FadeIn(warning_icon, scale=0.5), run_time=0.5)
        # The Solution: Bias adjustment opens the green route
        # Draw a path from start to bottom road
        reroute_path = CubicBezier(
            road_top.get_left() + LEFT,     # Start
            road_top.get_left() + RIGHT,    # Control 1
            road_bottom.get_left() + LEFT,  # Control 2
            road_bottom.get_left() + RIGHT  # End
        )
        reroute_arrow = Arrow(
            start=road_top.get_left() + LEFT, 
            end=road_bottom.get_left() + RIGHT, 
            path_arc=-1.5, 
            color=GREEN, 
            buff=0
        )
        # New cars appearing and taking the bottom route
        new_cars = VGroup(*[Dot(color=GREEN) for _ in range(5)])
        # Arrange them initially off-screen or at start
        for i, car in enumerate(new_cars):
            car.move_to(road_top.get_left() + LEFT * (i+1))
        self.play(
            road_bottom.animate.set_color(GREEN),
            Create(reroute_arrow),
            run_time=1.0
        )
        # Animate flow to bottom road
        animations = []
        for i, car in enumerate(new_cars):
            # Path: Curve then straight along bottom road
            path = VMobject()
            path.append_points(reroute_arrow.get_points())
            path.add_line_to(road_bottom.get_right())
            # Staggered animation
            animations.append(
                MoveAlongPath(car, path, run_time=3, rate_func=linear)
            )
        self.play(AnimationGroup(*animations, lag_ratio=0.3), run_time=4.0)
        # Final Hold
        self.wait(2)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 18.62
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
