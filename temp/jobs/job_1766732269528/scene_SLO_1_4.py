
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
                # ---------------------------------------------------------
        # 1. SETUP: SCENE ELEMENTS
        # ---------------------------------------------------------
        # Title
        title = Text("Dynamic Load Balancing", font_size=40, weight=BOLD)
        title.to_edge(UP)
        self.play(Write(title), run_time=1)
        # Expert Buckets (Visualized as U-shaped containers)
        def create_bucket(label_text, color, pos):
            # Bottom and sides
            bottom = Line(start=LEFT, end=RIGHT, color=color).set_width(1.5)
            left = Line(start=UP, end=DOWN, color=color).set_height(1).next_to(bottom, UP, buff=0, aligned_edge=LEFT)
            right = Line(start=UP, end=DOWN, color=color).set_height(1).next_to(bottom, UP, buff=0, aligned_edge=RIGHT)
            container = VGroup(bottom, left, right)
            # Label
            label = Text(label_text, font_size=20, color=color).next_to(bottom, DOWN)
            # Bias Bar (Indicator of priority)
            bias_bg = Rectangle(width=0.2, height=1, color=GREY, fill_opacity=0.2).next_to(right, RIGHT, buff=0.2)
            bias_val = Rectangle(width=0.2, height=0.8, color=YELLOW, fill_opacity=1).align_to(bias_bg, DOWN)
            bias_label = MathTex("b_i", font_size=24).next_to(bias_bg, UP, buff=0.1)
            group = VGroup(container, label, bias_bg, bias_val, bias_label).move_to(pos)
            return group, bias_val # Return value bar separately for animation
        # Create 3 Experts
        expert_left_grp, bias_left = create_bucket("Expert A", BLUE, DL * 1.5 + LEFT * 1.5)
        expert_mid_grp, bias_mid = create_bucket("Expert B", RED, DOWN * 1.5)
        expert_right_grp, bias_right = create_bucket("Expert C", TEAL, DR * 1.5 + RIGHT * 1.5)
        experts = VGroup(expert_left_grp, expert_mid_grp, expert_right_grp)
        self.play(FadeIn(experts), run_time=1.5)
        # ---------------------------------------------------------
        # 2. PHASE 1: THE JAM (Overloading the Middle Expert)
        # ---------------------------------------------------------
        # Narration Sync: "If everyone wants the same expert, the system jams."
        # Source of data packets at the top
        source_point = UP * 2.5
        # Create a batch of packets destined for the middle
        packets_jam = VGroup()
        for i in range(12):
            dot = Dot(color=WHITE, radius=0.08)
            dot.move_to(source_point)
            packets_jam.add(dot)
        # Animate packets flowing to middle bucket
        # We manually calculate end positions to "stack" them
        animations = []
        jammed_packets = VGroup()
        for i, dot in enumerate(packets_jam):
            # Target position: Inside Expert B (Middle)
            # Simple grid stacking logic
            row = i // 4
            col = i % 4
            target = expert_mid_grp[0].get_bottom() + UP * (0.2 + row * 0.2) + LEFT * (0.4) + RIGHT * (col * 0.25)
            # Create path
            path = Line(source_point, target)
            anim = MoveAlongPath(dot, path, run_time=2, rate_func=linear)
            animations.append(anim)
            jammed_packets.add(dot)
        self.play(AnimationGroup(*animations, lag_ratio=0.1), run_time=4)
        # Show "Overload" indicator
        warning_icon = Text("!", color=RED, font_size=60, weight=BOLD).move_to(expert_mid_grp.get_center() + UP * 1.5)
        overload_text = Text("Overloaded", color=RED, font_size=24).next_to(warning_icon, UP)
        self.play(
            FadeIn(warning_icon), 
            FadeIn(overload_text), 
            expert_mid_grp[0].animate.set_color(RED_E), # Darken the bucket
            run_time=1.5
        )
        self.wait(1)
        # ---------------------------------------------------------
        # 3. PHASE 2: BIAS ADJUSTMENT (The Solution)
        # ---------------------------------------------------------
        # Narration Sync: "It dynamically adjusts a bias term... lowers priority."
        # Display the equation
        equation = MathTex(
            r"\text{Score}_i = \text{Affinity}_i + ", r"b_i"
        ).scale(0.9).to_edge(UP).shift(DOWN * 1)
        # Highlight b_i
        equation[1].set_color(YELLOW)
        self.play(
            FadeOut(title),
            Write(equation),
            run_time=2
        )
        # Animate the Bias Slider for Expert B going DOWN
        new_bias_height = 0.2
        arrow_indicator = Arrow(start=UP, end=DOWN, color=YELLOW).next_to(bias_mid, RIGHT)
        self.play(
            FadeIn(arrow_indicator),
            bias_mid.animate.stretch_to_fit_height(new_bias_height).align_to(bias_mid, DOWN),
            equation[1].animate.scale(0.8), # Visually shrink the term in equation
            run_time=3
        )
        self.play(FadeOut(arrow_indicator), FadeOut(warning_icon), FadeOut(overload_text), run_time=1)
        # ---------------------------------------------------------
        # 4. PHASE 3: REDISTRIBUTION (Auxiliary-Loss-Free)
        # ---------------------------------------------------------
        # Narration Sync: "...route traffic elsewhere, ensuring balance."
        strategy_text = Text("Auxiliary-Loss-Free Strategy", font_size=32, color=GREEN).next_to(equation, DOWN)
        self.play(Write(strategy_text), run_time=1.5)
        # Create new batch of packets
        packets_balanced = VGroup()
        balanced_anims = []
        # 16 packets, split between Left (A) and Right (C) because B is "expensive" (low bias)
        targets = [expert_left_grp, expert_right_grp]
        for i in range(16):
            dot = Dot(color=GOLD, radius=0.08) # Gold to show successful routing
            dot.move_to(source_point)
            packets_balanced.add(dot)
            # Determine target (alternate between A and C)
            target_expert = targets[i % 2]
            # Stacking logic for A and C
            row = (i // 2) // 4
            col = (i // 2) % 4
            # Calculate landing spot
            base_pos = target_expert[0].get_bottom()
            target_pos = base_pos + UP * (0.2 + row * 0.2) + LEFT * (0.4) + RIGHT * (col * 0.25)
            # Bezier curve for smooth flow
            # Control point pulls it wide to avoid the middle
            direction_mult = -1 if i % 2 == 0 else 1
            control_point = source_point + DOWN * 2 + RIGHT * (2 * direction_mult)
            path = CubicBezier(source_point, source_point + DOWN, control_point, target_pos)
            anim = MoveAlongPath(dot, path, run_time=2.5, rate_func=smooth)
            balanced_anims.append(anim)
        # Clear the jammed packets to make visual room (simulating processing)
        self.play(
            FadeOut(jammed_packets),
            expert_mid_grp[0].animate.set_color(RED), # Reset color
            run_time=1
        )
        # Run the balanced flow
        self.play(AnimationGroup(*balanced_anims, lag_ratio=0.15), run_time=5)
        # Final visual cues for success
        check_left = Text("✔", color=GREEN).next_to(expert_left_grp, UP)
        check_right = Text("✔", color=GREEN).next_to(expert_right_grp, UP)
        self.play(
            FadeIn(check_left),
            FadeIn(check_right),
            run_time=1
        )
        # ---------------------------------------------------------
        # 5. HOLD & FADE (Timing Adjustment)
        # ---------------------------------------------------------
        self.wait(2)
        # Cleanup for next scene
        self.play(
            FadeOut(packets_balanced),
            FadeOut(experts),
            FadeOut(equation),
            FadeOut(strategy_text),
            FadeOut(check_left),
            FadeOut(check_right),
            run_time=2
        )
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 29.852
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
