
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
                # Scene 3: Innovative Routing: The Auxiliary-Loss-Free Load Balancing Strategy - Part 5
                # Setup objects
                token = Circle(radius=0.4, color=GOLD, fill_opacity=1).move_to(3 * UP)
                token_label = MathTex(r"x", color=BLACK).scale(0.8).move_to(token.get_center())
                token_group = VGroup(token, token_label)
                experts = VGroup(*[
                    Square(side_length=1.5, color=BLUE_E, fill_opacity=0.5)
                    for _ in range(3)
                ]).arrange(RIGHT, buff=2).shift(2 * DOWN)
                expert_labels = VGroup(*[
                    MathTex(f"E_{i+1}").move_to(exp.get_center())
                    for i, exp in enumerate(experts)
                ])
                # Routing Logic Visualization elements
                # Bar chart representing Score + Bias
                bar_bg = Rectangle(height=2, width=0.5, color=GREY, fill_opacity=0.2)
                affinity_bar = Rectangle(height=0.8, width=0.5, color=TEAL, fill_opacity=1) # The real score
                bias_bar = Rectangle(height=0.8, width=0.5, color=RED, fill_opacity=1) # The bias
                # Arrange bars: Affinity bottom, Bias top
                affinity_bar.align_to(bar_bg.get_bottom(), DOWN)
                bias_bar.next_to(affinity_bar, UP, buff=0)
                score_group = VGroup(bar_bg, affinity_bar, bias_bar).next_to(token, RIGHT)
                score_label = Tex("Routing Score", font_size=24).next_to(score_group, UP)
                # Path
                target_expert = experts[1] # Middle expert
                path = Line(token.get_bottom(), target_expert.get_top(), color=GREEN, stroke_width=4)
                path.add_tip(tip_length=0.2)
                # Equations
                eq_routing = MathTex(
                    r"\text{Routing} = ", r"\text{Affinity}", r" + ", r"\text{Bias}"
                ).scale(0.9)
                eq_routing[1].set_color(TEAL)
                eq_routing[3].set_color(RED)
                eq_calc = MathTex(
                    r"\text{Calculation} = ", r"\text{Affinity}"
                ).scale(0.9)
                eq_calc[1].set_color(TEAL)
                # Grouping for layout
                eq_group = VGroup(eq_routing, eq_calc).arrange(DOWN, buff=0.8, aligned_edge=LEFT).to_corner(UL)
                # 1. Introduction - The Routing Decision
                self.play(
                    FadeIn(token_group),
                    Create(experts),
                    Write(expert_labels),
                    run_time=1.5
                )
                self.play(
                    FadeIn(score_group),
                    Write(score_label),
                    run_time=1
                )
                # Narration: "DeepSeek-V3 uses this biased score *only* to decide where to send the token."
                self.play(
                    Create(path),
                    run_time=1
                )
                self.play(
                    MoveAlongPath(token_group, path),
                    score_group.animate.move_to(target_expert.get_right() + RIGHT * 0.5),
                    score_label.animate.next_to(target_expert, RIGHT, buff=0.8).shift(UP),
                    run_time=2,
                    rate_func=linear
                )
                # 2. Inside the Node - The Separation
                # Zoom effect / Focus on the middle expert
                self.play(
                    FadeOut(experts[0]), FadeOut(experts[2]),
                    FadeOut(expert_labels[0]), FadeOut(expert_labels[2]),
                    FadeOut(path),
                    target_expert.animate.scale(2).move_to(ORIGIN),
                    expert_labels[1].animate.scale(2).move_to(ORIGIN + UP * 1.5),
                    token_group.animate.move_to(ORIGIN + LEFT * 2),
                    score_group.animate.scale(1.5).next_to(ORIGIN, RIGHT, buff=1),
                    FadeOut(score_label),
                    run_time=2
                )
                # Narration: "However, once the token arrives..."
                # Create a visual "Filter" or "Gate"
                gate_box = Rectangle(width=3, height=4, color=WHITE).move_to(ORIGIN)
                gate_label = Text("Gating Logic", font_size=24).next_to(gate_box, UP)
                # Visualize the separation
                # Move score into the "gate" (the expert)
                self.play(
                    score_group.animate.move_to(ORIGIN),
                    FadeOut(token_group), # Token is consumed by process
                    run_time=1.5
                )
                # Narration: "...the actual calculation uses the original, unbiased affinity score."
                # Split the bars
                self.play(
                    bias_bar.animate.shift(RIGHT * 2 + UP * 0.5),
                    affinity_bar.animate.shift(RIGHT * 2 + DOWN * 0.5),
                    FadeOut(bar_bg),
                    run_time=2
                )
                # Reject the Bias
                cross = Cross(bias_bar, color=RED)
                calc_box = Square(side_length=1, color=TEAL).next_to(affinity_bar, RIGHT, buff=0.5)
                calc_icon = MathTex(r"\Sigma").move_to(calc_box)
                self.play(
                    Create(cross),
                    Create(calc_box),
                    Write(calc_icon),
                    run_time=1.5
                )
                self.play(
                    FadeOut(bias_bar),
                    FadeOut(cross),
                    affinity_bar.animate.move_to(calc_box.get_center()),
                    run_time=1.5
                )
                # Flash the calculation box to show processing
                self.play(
                    calc_box.animate.set_fill(TEAL, opacity=0.5),
                    rate_func=linear,
                    run_time=0.5
                )
                self.play(
                    calc_box.animate.set_fill(TEAL, opacity=0),
                    rate_func=linear,
                    run_time=0.5
                )
                # 3. Equation Summary
                # Narration: "This ensures the routing is balanced, but the mathematical reasoning remains pure."
                # Clean up visuals to show equations
                visuals_to_fade = VGroup(target_expert, expert_labels[1], gate_box, gate_label, calc_box, calc_icon, affinity_bar)
                self.play(
                    FadeOut(visuals_to_fade),
                    run_time=1
                )
                # Show the comparison equations prominently
                self.play(
                    Write(eq_routing),
                    run_time=2
                )
                self.wait(1)
                self.play(
                    Write(eq_calc),
                    run_time=2
                )
                # Highlight the difference
                frame_routing = SurroundingRectangle(eq_routing, color=GREEN, buff=0.2)
                frame_calc = SurroundingRectangle(eq_calc, color=TEAL, buff=0.2)
                self.play(
                    Create(frame_routing),
                    run_time=1
                )
                self.play(
                    Transform(frame_routing, frame_calc),
                    run_time=1
                )
                self.wait(2)
        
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
