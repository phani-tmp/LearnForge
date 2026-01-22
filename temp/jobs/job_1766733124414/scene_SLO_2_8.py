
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
                # 1. Architecture Visualization: Powerful & Efficient
        # Create a visual metaphor for the architecture: Shared Knowledge + Fine-Grained Experts
        # Shared Knowledge: A solid central block
        shared_block = Rectangle(width=1.5, height=4, color=BLUE, fill_opacity=0.5, stroke_width=2)
        shared_text = MathTex(r"\text{Shared}", font_size=24, color=WHITE).rotate(PI/2).move_to(shared_block)
        shared_group = VGroup(shared_block, shared_text).shift(LEFT * 2.5)
        # Fine-Grained Experts: A grid of smaller units
        experts = VGroup()
        rows, cols = 8, 3
        for i in range(rows):
            for j in range(cols):
                expert = Square(side_length=0.4, color=TEAL, fill_opacity=0.6, stroke_width=1)
                # Position in a grid to the right
                expert.move_to(RIGHT * 0.5 + UP * (i - rows/2 + 0.5) * 0.6 + RIGHT * (j * 0.6))
                experts.add(expert)
        experts_text = MathTex(r"\text{Fine-Grained Experts}", font_size=24, color=TEAL).next_to(experts, UP)
        experts_group = VGroup(experts, experts_text)
        # Connections: Flow from Shared to Experts
        connections = VGroup()
        for i in range(0, rows, 2): # sparse connections for visual clarity
            start_point = shared_block.get_right() + DOWN * (i - rows/2 + 0.5) * 0.4
            end_point = experts[i*cols].get_left()
            line = Line(start_point, end_point, stroke_width=1, color=GREY_B)
            connections.add(line)
        full_arch = VGroup(shared_group, experts_group, connections).move_to(ORIGIN)
        # ANIMATION: Reveal Architecture
        self.play(
            FadeIn(shared_group, shift=RIGHT),
            FadeIn(experts_group, shift=LEFT),
            Create(connections),
            run_time=1.5,
            rate_func=smooth
        )
        # ANIMATION: Pulse/Glow to show "Incredibly Powerful"
        # Flash connections and experts
        self.play(
            connections.animate.set_color(GOLD),
            experts.animate.set_color(YELLOW).set_stroke(width=2),
            run_time=1.0,
            rate_func=linear
        )
        self.play(
            connections.animate.set_color(GREY_B),
            experts.animate.set_color(TEAL).set_stroke(width=1),
            run_time=1.0,
            rate_func=linear
        )
        # 2. Performance vs Cost Graph
        # Transition: Fade out architecture, Fade in Axes
        axes = Axes(
            x_range=[0, 10, 1],
            y_range=[0, 10, 2],
            x_length=7,
            y_length=4.5,
            axis_config={"color": WHITE, "include_tip": False},
        ).center()
        x_label = axes.get_x_axis_label(MathTex(r"\text{Scale / Training}", font_size=24))
        y_label = axes.get_y_axis_label(MathTex(r"\text{Metric}", font_size=24))
        # Performance Curve (Logarithmic/Saturating growth - High)
        perf_curve = axes.plot(lambda x: 9 * (1 - np.exp(-0.6 * x)), color=GREEN, stroke_width=4)
        perf_label = MathTex(r"\text{Performance}", color=GREEN, font_size=28).next_to(perf_curve.get_end(), RIGHT, buff=0.1)
        # Cost Curve (Flat/Low Linear - Efficient)
        cost_curve = axes.plot(lambda x: 1.5 + 0.1 * x, color=RED, stroke_width=4)
        cost_label = MathTex(r"\text{Cost}", color=RED, font_size=28).next_to(cost_curve.get_end(), RIGHT, buff=0.1)
        graph_group = VGroup(axes, x_label, y_label, perf_curve, perf_label, cost_curve, cost_label)
        self.play(
            ReplacementTransform(full_arch, axes),
            Write(x_label),
            Write(y_label),
            run_time=1.5,
            rate_func=smooth
        )
        # ANIMATION: Draw lines
        self.play(
            Create(perf_curve),
            Create(cost_curve),
            run_time=2.5,
            rate_func=linear
        )
        self.play(
            Write(perf_label),
            Write(cost_label),
            run_time=1.0
        )
        self.wait(1.0)
        # 3. Final Shot: DeepSeek Logo & "Efficient Intelligence"
        # Clear Graph
        self.play(FadeOut(graph_group), run_time=1.0)
        # Logo Construction (Geometric Hexagon + D)
        hexagon = RegularPolygon(n=6, color=BLUE, fill_opacity=0.0, stroke_width=6).scale(1.2)
        inner_d = MathTex(r"\textbf{D}", font_size=100, color=BLUE)
        logo_text = MathTex(r"\text{Efficient Intelligence}", font_size=48, color=WHITE)
        logo_text.next_to(hexagon, DOWN, buff=0.5)
        logo_group = VGroup(hexagon, inner_d, logo_text)
        # Animate Logo
        self.play(
            Create(hexagon),
            Write(inner_d),
            run_time=1.5,
            rate_func=smooth
        )
        # Flash effect on the logo
        self.play(
            hexagon.animate.set_fill(BLUE, opacity=0.3),
            Write(logo_text),
            run_time=1.5,
            rate_func=smooth
        )
        # Final hold
        self.wait(2.24)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 15.74
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
