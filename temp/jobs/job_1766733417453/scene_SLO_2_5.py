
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
                # Scene 2: The Architecture: DeepSeekMoE and Mixture-of-Experts - Part 5
        # Duration: ~25 Seconds
        # 1. SETUP OBJECTS
        # Central "Shared Expert" Pillar
        shared_expert = Rectangle(height=4.5, width=1.5, color=GOLD, fill_opacity=0.15).move_to(ORIGIN)
        shared_label = MathTex(r"\text{Shared}", color=GOLD, font_size=36).move_to(shared_expert.get_top() + UP * 0.4)
        foundation_text = MathTex(r"\text{Foundation}", color=GOLD_B, font_size=24).move_to(shared_expert.get_center() + DOWN * 1.5)
        grammar_text = MathTex(r"\text{Grammar}", color=GOLD_B, font_size=24).move_to(shared_expert.get_center() + DOWN * 0.5)
        # Routed Experts (Nodes surrounding the pillar)
        # Arranged in two columns, left and right
        left_experts = VGroup(*[Circle(radius=0.5, color=BLUE_E, fill_opacity=0.3) for _ in range(3)])
        right_experts = VGroup(*[Circle(radius=0.5, color=GREEN_E, fill_opacity=0.3) for _ in range(3)])
        left_experts.arrange(DOWN, buff=0.8).next_to(shared_expert, LEFT, buff=2)
        right_experts.arrange(DOWN, buff=0.8).next_to(shared_expert, RIGHT, buff=2)
        all_routed = VGroup(left_experts, right_experts)
        routed_label = MathTex(r"\text{Routed Experts}", color=WHITE, font_size=36).move_to(UP * 3.5)
        # Connection Lines (Input -> Shared -> Routed)
        input_point = DOWN * 3.5
        input_lines = VGroup(
            Line(input_point + LEFT, shared_expert.get_bottom(), color=GREY, stroke_opacity=0.5),
            Line(input_point, shared_expert.get_bottom(), color=GREY, stroke_opacity=0.5),
            Line(input_point + RIGHT, shared_expert.get_bottom(), color=GREY, stroke_opacity=0.5)
        )
        # Output lines from Shared to Routed
        dist_lines = VGroup()
        for expert in left_experts:
            dist_lines.add(Line(shared_expert.get_left(), expert.get_right(), color=BLUE_E, stroke_opacity=0.3))
        for expert in right_experts:
            dist_lines.add(Line(shared_expert.get_right(), expert.get_left(), color=GREEN_E, stroke_opacity=0.3))
        # 2. ANIMATION SEQUENCE
        # Phase 1: Architecture Construction (0s - 4s)
        self.play(
            Create(shared_expert),
            Write(shared_label),
            Create(input_lines),
            run_time=2,
            rate_func=smooth
        )
        self.play(
            FadeIn(left_experts, shift=RIGHT),
            FadeIn(right_experts, shift=LEFT),
            Create(dist_lines),
            Write(routed_label),
            run_time=2,
            rate_func=smooth
        )
        # Phase 2: Shared Experts - The Foundation (4s - 10s)
        # Narration: "Shared experts are always active—they handle common knowledge..."
        self.play(
            shared_expert.animate.set_fill(GOLD, opacity=0.4).set_stroke(width=6),
            Write(grammar_text),
            Write(foundation_text),
            run_time=1.5
        )
        # Create a continuous flow of "Gold" data through the ORIGIN
        gold_packets = VGroup(*[Dot(color=GOLD) for _ in range(6)])
        # Animate packets moving up through the shared pillar
        animations_gold = []
        for i, packet in enumerate(gold_packets):
            # Staggered start positions at DOWN
            start = input_point + (RIGHT * ((i%3)-1) * 0.5)
            packet.move_to(start)
            path = Line(start, start + UP*7) # Straight up through pillar
            anim = MoveAlongPath(packet, path, run_time=3, rate_func=linear)
            animations_gold.append(anim)
        self.play(LaggedStart(*animations_gold, lag_ratio=0.3), run_time=4.5)
        self.remove(gold_packets) # Cleanup
        # Phase 3: Routed Experts - Specialists (10s - 25s)
        # Narration: "Routed experts are the specialists called in for specific topics..."
        # Highlight Coding Expert (UP Left)
        coding_expert = left_experts[0]
        coding_label = MathTex(r"\text{Coding}", color=BLUE, font_size=24).next_to(coding_expert, LEFT)
        self.play(
            coding_expert.animate.set_color(BLUE).set_fill(BLUE, opacity=0.8),
            Write(coding_label),
            shared_expert.animate.set_fill(GOLD, opacity=0.15).set_stroke(width=4), # Dim shared slightly
            run_time=1.5
        )
        # Data flow for Coding: Input -> Shared -> Coding Node
        blue_packets = VGroup(*[Dot(color=BLUE_A) for _ in range(4)])
        blue_anims = []
        for packet in blue_packets:
            p1 = Line(input_point, shared_expert.get_center())
            p2 = Line(shared_expert.get_center(), coding_expert.get_center())
            # Combine paths
            blue_anims.append(
                Succession(
                    MoveAlongPath(packet, p1, run_time=1, rate_func=linear),
                    MoveAlongPath(packet, p2, run_time=1, rate_func=linear),
                    Indicate(coding_expert, color=BLUE, scale_factor=1.2)
                )
            )
        self.play(LaggedStart(*blue_anims, lag_ratio=0.4), run_time=4)
        # Highlight Chemistry Expert (DOWN Right)
        chem_expert = right_experts[2]
        chem_label = MathTex(r"\text{Chemistry}", color=GREEN, font_size=24).next_to(chem_expert, RIGHT)
        self.play(
            coding_expert.animate.set_fill(opacity=0.3), # Dim coding
            chem_expert.animate.set_color(GREEN).set_fill(GREEN, opacity=0.8),
            Write(chem_label),
            run_time=1.5
        )
        # Data flow for Chemistry: Input -> Shared -> Chemistry Node
        green_packets = VGroup(*[Dot(color=GREEN_A) for _ in range(4)])
        green_anims = []
        for packet in green_packets:
            p1 = Line(input_point, shared_expert.get_center())
            p2 = Line(shared_expert.get_center(), chem_expert.get_center())
            green_anims.append(
                Succession(
                    MoveAlongPath(packet, p1, run_time=1, rate_func=linear),
                    MoveAlongPath(packet, p2, run_time=1, rate_func=linear),
                    Indicate(chem_expert, color=GREEN, scale_factor=1.2)
                )
            )
        self.play(LaggedStart(*green_anims, lag_ratio=0.4), run_time=4)
        # Final State: Show both active to imply versatility
        self.play(
            coding_expert.animate.set_fill(opacity=0.8),
            chem_expert.animate.set_fill(opacity=0.8),
            shared_expert.animate.set_fill(opacity=0.3),
            run_time=2
        )
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 25.052
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
