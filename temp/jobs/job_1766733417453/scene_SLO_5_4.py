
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
        # SETUP: Objects and Layout
        # ---------------------------------------------------------
        # 1. Equation Visualization
        equation = MathTex(
            r"\text{Total Score}", r"=", r"\text{Capability}", r"+", r"\text{Bias}"
        ).scale(0.9).to_edge(UP, buff=0.5)
        # Color Coding
        equation[2].set_color(BLUE)  # Capability
        equation[4].set_color(YELLOW) # Bias
        # 2. Router (Source)
        router_box = Rectangle(height=0.8, width=2, color=GREY, fill_opacity=0.2).to_edge(UP, buff=1.5)
        router_text = Text("Router", font_size=24).move_to(router_box)
        router_group = VGroup(router_box, router_text)
        # 3. Experts Setup
        # Expert A (Left) - The one that will get overloaded
        expert_a_pos = LEFT * 3.5 + DOWN * 2.0
        expert_a_box = Square(side_length=1.5, color=WHITE)
        expert_a_label = Text("Expert A", font_size=24).next_to(expert_a_box, DOWN)
        expert_a_group = VGroup(expert_a_box, expert_a_label).move_to(expert_a_pos)
        # Expert B (Right) - The backup
        expert_b_pos = RIGHT * 3.5 + DOWN * 2.0
        expert_b_box = Square(side_length=1.5, color=WHITE)
        expert_b_label = Text("Expert B", font_size=24).next_to(expert_b_box, DOWN)
        expert_b_group = VGroup(expert_b_box, expert_b_label).move_to(expert_b_pos)
        # 4. Score Bars (Capability + Bias)
        # Expert A: High Capability (2.0), Standard Bias (1.0) -> Total 3.0
        cap_a_height = 2.0
        bias_a_height = 1.0
        cap_bar_a = Rectangle(width=0.5, height=cap_a_height, color=BLUE, fill_opacity=0.8)
        bias_bar_a = Rectangle(width=0.5, height=bias_a_height, color=YELLOW, fill_opacity=0.8)
        # Stacking bars for A
        cap_bar_a.next_to(expert_a_box, UP, buff=0.2)
        bias_bar_a.next_to(cap_bar_a, UP, buff=0)
        bars_a = VGroup(cap_bar_a, bias_bar_a)
        # Expert B: Lower Capability (1.5), Standard Bias (1.0) -> Total 2.5
        cap_b_height = 1.5
        bias_b_height = 1.0
        cap_bar_b = Rectangle(width=0.5, height=cap_b_height, color=BLUE, fill_opacity=0.8)
        bias_bar_b = Rectangle(width=0.5, height=bias_b_height, color=YELLOW, fill_opacity=0.8)
        # Stacking bars for B
        cap_bar_b.next_to(expert_b_box, UP, buff=0.2)
        bias_bar_b.next_to(cap_bar_b, UP, buff=0)
        bars_b = VGroup(cap_bar_b, bias_bar_b)
        # ---------------------------------------------------------
        # ANIMATION SEQUENCE
        # ---------------------------------------------------------
        # Intro: Show Equation and Setup (0s - 4s)
        self.play(Write(equation), run_time=1.5)
        self.play(
            FadeIn(router_group),
            FadeIn(expert_a_group), FadeIn(bars_a),
            FadeIn(expert_b_group), FadeIn(bars_b),
            run_time=1.5
        )
        self.wait(1)
        # Explanation: Highlight Components (4s - 8s)
        # "Every expert has a base affinity score..."
        self.play(
            Indicate(equation[2], color=BLUE),
            Indicate(cap_bar_a, color=BLUE),
            Indicate(cap_bar_b, color=BLUE),
            run_time=1.5
        )
        # "...plus a bias value."
        self.play(
            Indicate(equation[4], color=YELLOW),
            Indicate(bias_bar_a, color=YELLOW),
            Indicate(bias_bar_b, color=YELLOW),
            run_time=1.5
        )
        # Action: Traffic flows to A (Highest Score) (8s - 13s)
        # Create packets
        packets = VGroup(*[Circle(radius=0.1, color=WHITE, fill_opacity=1) for _ in range(10)])
        # Helper to animate packets
        def send_packets(packet_subset, target_obj, path_arc=0):
            anims = []
            for p in packet_subset:
                p.move_to(router_box.get_bottom())
                if path_arc == 0:
                    path = Line(router_box.get_bottom(), target_obj.get_top())
                else:
                    path = ArcBetweenPoints(router_box.get_bottom(), target_obj.get_top(), angle=path_arc)
                anims.append(MoveAlongPath(p, path, rate_func=linear, run_time=1.5))
            return anims
        # Send first batch to A
        batch_1 = packets[:5]
        self.play(AnimationGroup(*send_packets(batch_1, expert_a_box), lag_ratio=0.2))
        # Simulate Overload on A
        # "If an expert is getting too much work..."
        load_indicator = Rectangle(width=1.5, height=0.01, color=RED, fill_opacity=0.5).align_to(expert_a_box, DOWN)
        load_full = Rectangle(width=1.5, height=1.5, color=RED, fill_opacity=0.5).move_to(expert_a_box)
        self.add(load_indicator)
        self.play(Transform(load_indicator, load_full), run_time=1.5)
        overload_label = Text("OVERLOAD", color=RED, font_size=20, weight=BOLD).move_to(expert_a_box)
        self.play(Write(overload_label), run_time=0.5)
        # Action: Dynamic Bias Adjustment (13s - 17s)
        # "...system automatically lowers their bias value."
        # Define the target state for A's bias bar (shrunk)
        new_bias_height = 0.2
        new_bias_bar_a = Rectangle(width=0.5, height=new_bias_height, color=YELLOW, fill_opacity=0.8)
        new_bias_bar_a.next_to(cap_bar_a, UP, buff=0)
        # Visual cue for reduction
        reduction_arrow = Arrow(start=bias_bar_a.get_right() + RIGHT*0.2, end=new_bias_bar_a.get_right() + RIGHT*0.2, color=RED, buff=0.1)
        self.play(
            Transform(bias_bar_a, new_bias_bar_a),
            Create(reduction_arrow),
            run_time=2
        )
        self.play(FadeOut(reduction_arrow))
        # Visual Comparison: B is now the winner
        # A Total = 2.0 + 0.2 = 2.2
        # B Total = 1.5 + 1.0 = 2.5
        # Highlight B
        winner_highlight = SurroundingRectangle(bars_b, color=GREEN, buff=0.1)
        self.play(Create(winner_highlight), run_time=1)
        self.play(FadeOut(winner_highlight))
        # Action: Traffic Diverts to B (17s - 21
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 23.204
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
