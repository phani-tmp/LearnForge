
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
                # Scene 1: The Big Picture: Introduction to DeepSeek-V3 - Part 5
        # Duration: Approx 26.5 seconds
        # 1. Setup Experts (Buckets)
        # We use simple geometric shapes to represent the "Experts" as buckets.
        bucket_width = 1.5
        bucket_height = 2.0
        bucket_buff = 1.0
        # Create the buckets (Experts)
        buckets = VGroup(*[
            VGroup(
                # The container
                Rectangle(width=bucket_width, height=bucket_height, color=WHITE, stroke_width=4),
                # The label
                MathTex(f"E_{i+1}", color=GREY_B).scale(0.8)
            ).arrange(DOWN, buff=0.2)
            for i in range(3)
        ])
        buckets.arrange(RIGHT, buff=bucket_buff)
        buckets.to_edge(DOWN, buff=1.0)
        # Create the "Water" (Data Load) placeholders
        # Initial state: Empty (height=0)
        water_levels = VGroup(*[
            Rectangle(
                width=bucket_width - 0.1, 
                height=0.01, 
                fill_opacity=1, 
                stroke_width=0
            ).move_to(b[0].get_bottom(), aligned_edge=DOWN)
            for b in buckets
        ])
        # Source of data (The Router/Faucet)
        source_point = UP * 2.5
        router_box = Square(side_length=0.5, color=GOLD).move_to(source_point)
        router_label = Text("Router", font_size=20).next_to(router_box, UP)
        # ---------------------------------------------------------
        # ANIMATION START
        # ---------------------------------------------------------
        # Phase 1: The Problem (Load Imbalance) - approx 8 seconds
        # ---------------------------------------------------------
        self.play(
            FadeIn(buckets, shift=UP),
            FadeIn(router_box, scale=0.5),
            Write(router_label),
            run_time=1.5
        )
        # Text for the problem
        problem_text = Text("Load Imbalance", font_size=36, color=RED).to_edge(UL, buff=1.0)
        self.play(Write(problem_text), run_time=1.0)
        # Create a flow to Expert 1 only
        flow_bad = Line(
            start=source_point, 
            end=buckets[0][0].get_top(), 
            stroke_width=6, 
            color=BLUE
        )
        self.play(ShowCreation(flow_bad), run_time=0.8)
        # Animate water filling Expert 1 to overflow
        # Target: Water height is significantly higher than bucket, turns RED
        water_bad_target = Rectangle(
            width=bucket_width - 0.1,
            height=bucket_height + 1.0, # Overflow
            fill_color=RED,
            fill_opacity=0.8,
            stroke_width=0
        ).move_to(buckets[0][0].get_bottom(), aligned_edge=DOWN)
        self.play(
            Transform(water_levels[0], water_bad_target, rate_func=linear),
            run_time=3.0
        )
        # Flash the overflow to emphasize the "Penalty"
        self.play(
            water_levels[0].animate.set_color(RED_E),
            Flash(water_levels[0].get_top(), color=RED, flash_radius=0.5),
            run_time=1.0
        )
        # ---------------------------------------------------------
        # Phase 2: The Solution Setup - approx 6 seconds
        # ---------------------------------------------------------
        # Clear the bad state
        self.play(
            FadeOut(flow_bad),
            FadeOut(water_levels[0]),
            FadeOut(problem_text),
            run_time=1.0
        )
        # Reset water levels for the good run
        water_levels = VGroup(*[
            Rectangle(
                width=bucket_width - 0.1, 
                height=0.01, 
                fill_opacity=0.8, 
                fill_color=TEAL,
                stroke_width=0
            ).move_to(b[0].get_bottom(), aligned_edge=DOWN)
            for b in buckets
        ])
        # Introduce DeepSeek Strategy
        solution_text = Text("Auxiliary-Loss-Free Strategy", font_size=32, color=TEAL).to_edge(UL, buff=1.0)
        bias_eq = MathTex(
            r"\text{Bias}_i \leftarrow \text{Bias}_i + \eta \cdot \text{Load}", 
            color=YELLOW
        ).scale(0.8).next_to(solution_text, DOWN, aligned_edge=LEFT)
        self.play(
            Write(solution_text),
            run_time=1.5
        )
        self.play(
            FadeIn(bias_eq, shift=RIGHT),
            run_time=1.5
        )
        # ---------------------------------------------------------
        # Phase 3: Dynamic Balancing - approx 8 seconds
        # ---------------------------------------------------------
        # Create balanced flows
        flows_good = VGroup(*[
            Line(
                start=source_point, 
                end=b[0].get_top(), 
                stroke_width=3, 
                color=TEAL
            )
            for b in buckets
        ])
        # Animate the "Router" adjusting (tilting/pulsing)
        self.play(
            router_box.animate.rotate(PI/4).set_color(TEAL),
            Create(flows_good),
            run_time=1.5
        )
        # Animate balanced filling
        # Targets: All buckets fill to 80% capacity (smoothly)
        water_good_targets = []
        for i, b in enumerate(buckets):
            target = Rectangle(
                width=bucket_width - 0.1,
                height=bucket_height * 0.8,
                fill_color=TEAL,
                fill_opacity=0.8,
                stroke_width=0
            ).move_to(b[0].get_bottom(), aligned_edge=DOWN)
            water_good_targets.append(target)
        # Group the transforms
        transforms = [
            Transform(w, t, rate_func=linear) 
            for w, t in zip(water_levels, water_good_targets)
        ]
        # Add a "Bias" indicator moving to show active regulation
        bias_indicator = Arrow(start=LEFT, end=RIGHT, color=YELLOW).next_to(router_box, LEFT)
        bias_label = MathTex(r"b").next_to(bias_indicator, UP, buff=0.1)
        self.play(
            FadeIn(bias_indicator),
            Write(bias_label),
            *transforms,
            run_time=4.0
        )
        # ---------------------------------------------------------
        # Phase 4: Conclusion - approx 4.5 seconds
        # ---------------------------------------------------------
        # Show "Perfect Balance" text
        balance_text = Text("Perfectly Balanced", font_size=24, color=GREEN).next_to(buckets, UP)
        self.play(
            flows_good.animate.set_opacity(0.2), # Dim the flow
            Write(balance_text),
            run_time=1.5
        )
        # Final highlight of the equation and the result
        self.play(
            Circumscribe(bias_eq, color=YELLOW),
            water_levels.animate.set_color(GREEN),
            run_time=2.0
        )
        self.wait(1)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 26.492
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
