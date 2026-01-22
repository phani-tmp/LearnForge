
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
                # Scene 2: Core Architecture Explained: Multi-Head Latent Attention (MLA) and Mixture-of-Experts (MoE) - Part 6
        # 1. SETUP OBJECTS
        # The Router (Traffic Cop)
        router_circle = Circle(radius=0.7, color=BLUE, fill_opacity=0.5).shift(LEFT * 4)
        router_icon = Star(n=5, outer_radius=0.3, inner_radius=0.1, color=WHITE, fill_opacity=1).move_to(router_circle)
        router_label = Text("Router", font_size=20).next_to(router_circle, UP)
        router_group = VGroup(router_circle, router_icon, router_label)
        # The Experts (Lanes)
        experts = VGroup()
        expert_labels = VGroup()
        for i in range(4):
            # Top expert is distinct (the popular one)
            color = GREY
            rect = Rectangle(height=1.2, width=2, color=color, fill_opacity=0.2)
            label = Text(f"Expert {i+1}", font_size=18).move_to(rect)
            experts.add(rect)
            expert_labels.add(label)
        experts.arrange(DOWN, buff=0.4).shift(RIGHT * 3)
        # Move labels to rects
        for i, label in enumerate(expert_labels):
            label.move_to(experts[i])
        expert_group = VGroup(experts, expert_labels)
        # 2. ANIMATION: SETUP (Approx 3s)
        self.play(
            FadeIn(router_group, shift=RIGHT),
            FadeIn(expert_group, shift=LEFT),
            run_time=2,
            rate_func=smooth
        )
        self.wait(1)
        # 3. ANIMATION: ROUTING COLLAPSE (Traffic Jam) (Approx 6s)
        # Create cars (dots) flowing ONLY to Expert 1 (Top one)
        cars_bad = VGroup()
        paths_bad = VGroup()
        target_expert = experts[0]
        for i in range(8):
            dot = Dot(color=YELLOW, radius=0.08)
            dot.move_to(router_circle.get_center())
            cars_bad.add(dot)
            # Line to top expert
            path = Line(router_circle.get_center(), target_expert.get_left())
            paths_bad.add(path)
        # Animate flow
        self.play(
            LaggedStart(
                *[MoveAlongPath(car, path, rate_func=linear, run_time=2) 
                  for car, path in zip(cars_bad, paths_bad)],
                lag_ratio=0.2
            ),
            run_time=3
        )
        # Jam Effect
        self.play(
            experts[0].animate.set_color(RED).set_fill(RED, opacity=0.5),
            Flash(experts[0], color=RED, line_length=0.2),
            run_time=1
        )
        # Warning Text
        warning_text = Text("ROUTING COLLAPSE", color=RED, font_size=36).to_edge(UP)
        warning_box = SurroundingRectangle(warning_text, color=RED, buff=0.2)
        warning_group = VGroup(warning_text, warning_box)
        self.play(Write(warning_group), run_time=1)
        self.wait(1)
        # 4. ANIMATION: PENALTY & AUX LOSS (Approx 7s)
        # Clear cars slightly
        self.play(FadeOut(cars_bad), run_time=0.5)
        # Penalty Weight drops down
        penalty_weight = Square(side_length=1.2, color=MAROON, fill_opacity=0.8)
        penalty_text = Text("Aux\nLoss", font_size=20, color=WHITE).move_to(penalty_weight)
        penalty_group = VGroup(penalty_weight, penalty_text).move_to(UP * 3)
        # Equation
        loss_eq = MathTex(
            r"\mathcal{L}_{total} = \mathcal{L}_{task} + ", 
            r"\lambda \mathcal{L}_{aux}",
            font_size=32
        ).next_to(router_circle, DOWN, buff=1)
        loss_eq[1].set_color(MAROON)
        self.play(
            penalty_group.animate.move_to(router_circle.get_top() + UP * 0.8),
            Write(loss_eq),
            run_time=2,
            rate_func=smooth
        )
        # Shake the router (Confusion)
        self.play(
            Wiggle(router_group, rotation_angle=0.05 * TAU, n_wiggles=4),
            experts[0].animate.set_color(GREY).set_fill(GREY, opacity=0.2), # Reset expert color
            FadeOut(warning_group),
            run_time=2
        )
        self.wait(1)
        # 5. ANIMATION: FORCED DISTRIBUTION (Approx 6s)
        # Cars go to ALL experts now, but router looks unsure
        cars_forced = VGroup()
        paths_forced = VGroup()
        target_indices = [0, 1, 2, 3, 0, 2, 1, 3] # Distribute evenly
        for i, target_idx in enumerate(target_indices):
            dot = Dot(color=GREEN, radius=0.08)
            dot.move_to(router_circle.get_center())
            cars_forced.add(dot)
            path = Line(router_circle.get_center(), experts[target_idx].get_left())
            paths_forced.add(path)
        # Question mark on router
        q_mark = Text("?", color=YELLOW, font_size=40).next_to(router_circle, UP, buff=0)
        self.play(FadeIn(q_mark, shift=UP), run_time=0.5)
        self.play(
            LaggedStart(
                *[MoveAlongPath(car, path, rate_func=linear, run_time=2.5) 
                  for car, path in zip(cars_forced, paths_forced)],
                lag_ratio=0.15
            ),
            # Highlight experts as they receive cars
            LaggedStart(
                *[Flash(experts[idx], color=GREEN, line_length=0.1, flash_radius=0.5) 
                  for idx in target_indices],
                lag_ratio=0.15
            ),
            run_time=4
        )
        self.wait(2) # Final pause to reach ~23s
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 23.06
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
