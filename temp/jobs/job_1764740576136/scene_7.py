
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("SLO 7: The Importance of Scali", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Setup Axes for the Softmax function
        axes = Axes(
            x_range=[-2, 8, 2],
            y_range=[0, 1.2, 0.5],
            x_length=7,
            y_length=4,
            axis_config={"include_tip": False, "color": GREY},
        ).shift(DOWN * 0.5)
        # Define Softmax-like curve (Sigmoid for visualization)
        curve_fn = lambda x: 1 / (1 + np.exp(-x))
        curve = axes.plot(curve_fn, color=YELLOW, stroke_width=3)
        # Labels
        label_axis = axes.get_axis_labels(
            x_label=Text("Dot Product", font_size=16), 
            y_label=Text("Softmax", font_size=16)
        )
        # Dot starting at 0 (center)
        x_start = 0
        p_start = axes.c2p(x_start, curve_fn(x_start))
        dot = Dot(point=p_start, color=BLUE, radius=0.15)
        # 1. State: Large Dot Product (Problem)
        # When d_k is large, dot product grows, pushing into saturation
        x_large = 6
        p_large = axes.c2p(x_large, curve_fn(x_large))
        label_problem = Text("Large d_k", font_size=24, color=RED).next_to(p_large, UP, buff=0.2).shift(LEFT)
        # Helper to create tangent lines
        def get_tangent(x_val, color):
            slope = curve_fn(x_val) * (1 - curve_fn(x_val))
            angle = np.arctan(slope)
            line = Line(LEFT, RIGHT, color=color, stroke_width=4).set_length(2.5)
            line.rotate(angle)
            line.move_to(axes.c2p(x_val, curve_fn(x_val)))
            return line
        tangent_bad = get_tangent(x_large, RED)
        label_grad_bad = Text("Gradient ~ 0", font_size=24, color=RED).next_to(tangent_bad, DOWN, buff=0.1)
        # 2. State: Scaled (Solution)
        # Dividing by sqrt(d_k) brings value back to linear region
        x_scaled = 1
        p_scaled = axes.c2p(x_scaled, curve_fn(x_scaled))
        tangent_good = get_tangent(x_scaled, GREEN)
        label_grad_good = Text("Good Gradient", font_size=24, color=GREEN).next_to(tangent_good, UP, buff=0.1).shift(LEFT*0.5)
        # Title / Instruction
        text_scale = Text("Scale by 1 / sqrt(d_k)", font_size=36, color=TEAL).to_edge(UP)
        # --- ANIMATION SEQUENCE ---
        # Setup
        self.add(axes, curve, label_axis, dot)
        self.wait(0.5)
        # Act 1: The Problem (Vanishing Gradient)
        # Dot moves to saturation region
        self.play(
            dot.animate.move_to(p_large),
            FadeIn(label_problem, shift=UP),
            run_time=1.5
        )
        # Show flat tangent
        self.play(
            Create(tangent_bad),
            Write(label_grad_bad),
            run_time=1
        )
        self.wait(0.5)
        # Act 2: The Fix (Scaling)
        # Show scaling formula
        self.play(
            Write(text_scale),
            FadeOut(tangent_bad),
            FadeOut(label_grad_bad),
            FadeOut(label_problem),
            run_time=1
        )
        # Move dot back to healthy region
        self.play(
            dot.animate.move_to(p_scaled),
            run_time=1.5
        )
        # Show steep tangent
        self.play(
            Create(tangent_good),
            Write(label_grad_good),
            run_time=1
        )
        self.wait(1)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
