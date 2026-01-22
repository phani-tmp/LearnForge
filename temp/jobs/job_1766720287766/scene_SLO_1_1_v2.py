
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
                The QuadraticBezier class caused a NameError. This class might be missing or named differently depending on the Manim version. To fix this, I replaced QuadraticBezier with a ParametricFunction that manually implements the quadratic Bézier formula $B(t) = (1-t)^2 P_0 + 2(1-t)t P_1 + t^2 P_2$. This ensures the curve renders correctly in any environment.
                # --- ASSETS SETUP ---
                # 1. The Floor
                floor = Line(start=LEFT * 8 + DOWN * 3, end=RIGHT * 8 + DOWN * 3, color=GREY)
                # 2. The Child (Geometric Stick Figure)
                # Head
                head = Circle(radius=0.4, color=WHITE, stroke_width=4)
                head.move_to(LEFT * 5 + UP * 0)
                # Body
                body = Line(head.get_bottom(), head.get_bottom() + DOWN * 1.5, color=WHITE, stroke_width=4)
                # Legs
                leg_l = Line(body.get_end(), body.get_end() + DOWN * 1.5 + LEFT * 0.5, color=WHITE, stroke_width=4)
                leg_r = Line(body.get_end(), body.get_end() + DOWN * 1.5 + RIGHT * 0.5, color=WHITE, stroke_width=4)
                # Arms (Right arm angled up for throwing)
                arm_l = Line(body.get_start() + DOWN * 0.3, body.get_start() + DOWN * 1.0 + LEFT * 0.4, color=WHITE, stroke_width=4)
                arm_r = Line(body.get_start() + DOWN * 0.3, body.get_start() + UP * 0.3 + RIGHT * 0.8, color=WHITE, stroke_width=4)
                # Group and Position Child
                child = VGroup(head, body, leg_l, leg_r, arm_l, arm_r)
                child.move_to(LEFT * 5 + DOWN * 1.2)
                # 3. The Toy Basket
                basket_w = 1.4
                basket_h = 1.0
                basket_bottom = Line(ORIGIN, RIGHT * basket_w, color=GOLD, stroke_width=6)
                basket_l = Line(ORIGIN, UP * basket_h, color=GOLD, stroke_width=6).next_to(basket_bottom, UP, aligned_edge=LEFT, buff=0)
                basket_r = Line(ORIGIN, UP * basket_h, color=GOLD, stroke_width=6).next_to(basket_bottom, UP, aligned_edge=RIGHT, buff=0)
                basket = VGroup(basket_bottom, basket_l, basket_r)
                basket.move_to(RIGHT * 4 + DOWN * 2.5)
                # 4. The Red Ball
                ball = Circle(radius=0.18, color=RED, fill_opacity=1, stroke_color=WHITE, stroke_width=2)
                # Position ball at the end of the child's throwing hand
                ball.move_to(arm_r.get_end())
                # 5. The Path (Trajectory)
                p_start = ball.get_center()
                p_end = basket.get_center() + UP * 0.3 # Target point inside basket
                p_control = (p_start + p_end) / 2 + UP * 3.5 # Control point for parabolic arc
                # FIX: Use ParametricFunction instead of QuadraticBezier to avoid NameError
                trajectory_curve = ParametricFunction(
                    lambda t: (1-t)**2 * p_start + 2*(1-t)*t * p_control + t**2 * p_end,
                    t_range=[0, 1],
                    color=WHITE
                )
                dotted_path = DashedVMobject(trajectory_curve, num_dashes=30, color=WHITE, dashed_ratio=0.5)
                # 6. Text Label (MathTex)
                path_label = MathTex(r"\text{Deterministic Path}", color=BLUE).scale(0.8)
                path_label.next_to(trajectory_curve, UP, buff=0.2)
                # --- ANIMATIONS ---
                # Phase 1: Scene Setup (1.5 seconds)
                self.play(
                    FadeIn(floor),
                    FadeIn(child),
                    FadeIn(basket),
                    FadeIn(ball),
                    run_time=1.5,
                    rate_func=smooth
                )
                # Phase 2: The Throw (4.0 seconds)
                # Ball moves along the bezier curve while the dotted line is created
                self.play(
                    MoveAlongPath(ball, trajectory_curve),
                    Create(dotted_path),
                    Write(path_label),
                    run_time=4.0,
                    rate_func=linear
                )
                # Phase 3: Settle/Wait (1.984 seconds)
                # Total time approx 7.484s
                self.wait(1.984)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 5
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
