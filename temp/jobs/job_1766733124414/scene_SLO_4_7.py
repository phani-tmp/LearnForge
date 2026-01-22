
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
                # Setup Experts (The Routers)
        experts = VGroup(*[
            Square(side_length=1.5, color=BLUE_E, fill_opacity=0.5, fill_color=BLACK)
            for _ in range(4)
        ]).arrange(RIGHT, buff=1.0).to_edge(DOWN)
        expert_labels = VGroup(*[
            Text(f"E{i+1}", font_size=24, color=WHITE).move_to(e.get_center())
            for i, e in enumerate(experts)
        ])
        # Load Bars (Visualizing Workload)
        # Initially zero height, positioned above experts
        load_bars = VGroup(*[
            Rectangle(width=1.5, height=0.1, color=WHITE, fill_opacity=0.8)
            .align_to(e.get_top(), DOWN).move_to(e.get_top() + UP*0.05)
            for e in experts
        ])
        # Source of data
        source = Dot(radius=0.2, color=WHITE).to_edge(UP)
        source_label = Text("Data Stream", font_size=24).next_to(source, UP)
        # Grouping for clean setup
        scene_setup = VGroup(experts, expert_labels, load_bars, source, source_label)
        self.play(FadeIn(scene_setup))
        # --- PART 1: CHAOTIC DISTRIBUTION (Imbalance) ---
        # Narration: "Initially chaotic..."
        packets_chaos = VGroup()
        chaos_targets = []
        # Create a biased distribution (Most go to Expert 1 (index 0))
        for i in range(20):
            p = Dot(radius=0.08, color=YELLOW)
            p.move_to(source.get_center())
            packets_chaos.add(p)
            # 70% chance to go to Expert 1, 10% to others
            target_idx = 0 if i < 14 else (i % 3) + 1
            chaos_targets.append(experts[target_idx])
        # Animate Chaos Flow
        # We animate packets moving and bars growing simultaneously
        chaos_animations = []
        for i, packet in enumerate(packets_chaos):
            target = chaos_targets[i]
            # Create a path
            path = Line(source.get_center(), target.get_center())
            chaos_animations.append(
                MoveAlongPath(packet, path, run_time=2, rate_func=linear)
            )
        # Bar growth targets (Simulated accumulation)
        # Expert 1 gets overloaded (Red), others low (Blue)
        target_bars_chaos = VGroup()
        for i, bar in enumerate(load_bars):
            new_height = 2.5 if i == 0 else 0.5
            new_color = RED if i == 0 else BLUE
            new_bar = Rectangle(width=1.5, height=new_height, color=new_color, fill_opacity=0.8, fill_color=new_color)
            new_bar.align_to(experts[i].get_top(), DOWN).move_to(experts[i].get_top() + UP*(new_height/2))
            target_bars_chaos.add(new_bar)
        self.play(
            AnimationGroup(*chaos_animations, lag_ratio=0.1),
            Transform(load_bars, target_bars_chaos, rate_func=linear, run_time=4)
        )
        self.wait(0.5)
        # --- PART 2: THE CORRECTION (Gamma Adjustment) ---
        # Narration: "Bias is lowered... or raised..."
        # Symbols for Gamma adjustment
        # Negative Gamma (Bias Down) for overloaded Expert 1
        neg_gamma = MathTex(r"-\gamma", color=RED).next_to(experts[0], UP, buff=0.5)
        arrow_down = Arrow(start=UP, end=DOWN, color=RED).scale(0.5).next_to(neg_gamma, DOWN, buff=0.1)
        # Positive Gamma (Bias Up) for underloaded Experts 2,3,4
        pos_gammas = VGroup()
        for i in range(1, 4):
            pg = MathTex(r"+\gamma", color=GREEN).next_to(experts[i], UP, buff=0.5)
            ar = Arrow(start=DOWN, end=UP, color=GREEN).scale(0.5).next_to(pg, UP, buff=0.1)
            pos_gammas.add(VGroup(pg, ar))
        # Explanation Text
        balance_text = Text("Balancing Bias...", font_size=36, color=TEAL).move_to(UP * 2)
        # Reset bars visually to represent "New Step" starting fresh but with new probabilities
        reset_bars = VGroup(*[
            Rectangle(width=1.5, height=0.1, color=WHITE, fill_opacity=0.8)
            .align_to(e.get_top(), DOWN).move_to(e.get_top() + UP*0.05)
            for e in experts
        ])
        self.play(
            FadeIn(balance_text),
            FadeOut(packets_chaos), # Clear old packets
            Transform(load_bars, reset_bars) # Reset load visualization
        )
        self.play(
            FadeIn(neg_gamma), FadeIn(arrow_down),
            FadeIn(pos_gammas)
        )
        # Animate the symbols "absorbing" into the experts to adjust bias
        self.play(
            neg_gamma.animate.move_to(experts[0].get_center()).scale(0.5).set_opacity(0),
            arrow_down.animate.move_to(experts[0].get_center()).scale(0.5).set_opacity(0),
            pos_gammas.animate.move_to(experts[1].get_center() + RIGHT * 1.5).scale(0.5).set_opacity(0), # Approximate merge
            run_time=1.5
        )
        # Show updated bias equation briefly
        bias_eq = MathTex(r"b_i \leftarrow b_i \pm \epsilon", color=YELLOW).next_to(experts, UP, buff=0.5)
        self.play(Transform(balance_text, bias_eq))
        self.wait(1)
        self.play(FadeOut(balance_text))
        # --- PART 3: BALANCED DISTRIBUTION ---
        # Narration: "Self-correcting loop... perfectly balanced."
        packets_balanced = VGroup()
        balanced_targets = []
        # Create an even distribution
        for i in range(24):
            p = Dot(radius=0.08, color=TEAL)
            p.move_to(source.get_center())
            packets_balanced.add(p)
            # Cycle through 0, 1, 2, 3 evenly
            target_idx = i % 4
            balanced_targets.append(experts[target_idx])
        # Balanced Flow Animations
        balanced_animations = []
        for i, packet in enumerate(packets_balanced):
            target = balanced_targets[i]
            path = Line(source.get_center(), target.get_center())
            balanced_animations.append(
                MoveAlongPath(packet, path, run_time=2, rate_func=linear)
            )
        # Balanced Bar Growth
        target_bars_balanced = VGroup()
        for i, bar in enumerate(load_bars):
            # Equal height, Green color indicating efficiency
            new_height = 1.5 
            new_bar = Rectangle(width=1.5, height=new_height, color=GREEN, fill_opacity=0.8, fill_color=GREEN)
            new_bar.align_to(experts[i].get_top(), DOWN).move_to(experts[i].get_top() + UP*(new_height/2))
            target_bars_balanced.add(new_bar)
        self.play(
            AnimationGroup(*balanced_animations, lag_ratio=0.1),
            Transform(load_bars, target_bars_balanced, rate_func=linear, run_time=5)
        )
        # Final static moment to show equality
        check_marks = VGroup(*[
            MathTex(r"\checkmark", color=WHITE).move_to(bar.get_center())
            for bar in target_bars_balanced
        ])
        self.play(FadeIn(check_marks))
        self.wait(2)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 17.924
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
