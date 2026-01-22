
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
                # Setup the scene
        separator = Line(UP * 4, DOWN * 4, color=GREY)
        title_left = MathTex(r"\textbf{Traditional MoE}", color=BLUE).to_edge(UP).shift(LEFT * 3.5)
        title_right = MathTex(r"\textbf{DeepSeekMoE}", color=GOLD).to_edge(UP).shift(RIGHT * 3.5)
        # 1. Create Traditional Experts (Left Side)
        # 8 Large blocks representing "General Contractors"
        left_experts = VGroup()
        for i in range(8):
            expert_box = Rectangle(height=1.0, width=1.8, color=BLUE, fill_opacity=0.5)
            expert_label = MathTex(r"E", font_size=36, color=WHITE)
            expert = VGroup(expert_box, expert_label)
            left_experts.add(expert)
        left_experts.arrange_in_grid(rows=4, cols=2, buff=0.3).move_to(LEFT * 3.5)
        label_gen = MathTex(r"\text{Few Large Experts}", font_size=32).next_to(left_experts, DOWN, buff=0.5)
        # 2. Create DeepSeek Experts (Right Side)
        # Initial state: Looks like Traditional (to show the origin)
        right_experts_initial = left_experts.copy().move_to(RIGHT * 3.5)
        # Change color to indicate potential for change
        for expert in right_experts_initial:
            expert[0].set_color(GOLD) # Change rectangle color
        # Final state: "Shattered" into fine-grained experts
        # Each large block becomes a grid of tiny blocks
        right_experts_final = VGroup()
        for i in range(8):
            # Create a cluster of small experts occupying the same space as one large expert
            cluster = VGroup()
            for j in range(25): # 5x5 grid = 25 small experts per large block -> 200 total
                shard = Rectangle(
                    height=0.15, 
                    width=0.3, 
                    color=GOLD, 
                    fill_opacity=0.8, 
                    stroke_width=1
                )
                cluster.add(shard)
            # Arrange the shards in a grid
            cluster.arrange_in_grid(rows=5, cols=5, buff=0.05)
            # Position this cluster where the corresponding large expert is
            cluster.move_to(right_experts_initial[i].get_center())
            right_experts_final.add(cluster)
        label_spec = MathTex(r"\text{Many Fine-Grained Experts}", font_size=32).next_to(right_experts_initial, DOWN, buff=0.5)
        # --- ANIMATION SEQUENCE (approx 21.86s) ---
        # 0-3s: Setup Split Screen
        self.play(
            Create(separator),
            Write(title_left),
            Write(title_right),
            run_time=2,
            rate_func=linear
        )
        # 3-6s: Show Traditional MoE
        self.play(
            FadeIn(left_experts, shift=UP),
            Write(label_gen),
            run_time=3,
            rate_func=linear
        )
        # 6-9s: Transition to Right Side (Start with large blocks)
        self.play(
            TransformFromCopy(left_experts, right_experts_initial),
            run_time=2,
            rate_func=linear
        )
        self.wait(1)
        # 9-14s: The "Shattering" Effect
        # Transform large blocks into the grid of shards
        # We explain this is breaking down into "specialized artisans"
        self.play(
            ReplacementTransform(right_experts_initial, right_experts_final),
            run_time=4,
            rate_func=linear
        )
        self.play(Write(label_spec), run_time=1)
        # 14-22s: Highlight Activity (Fine-grained activation)
        # Show that only specific small shards activate (flash white then back to gold)
        # This simulates routing to specific artisans
        active_shards = VGroup()
        # Pick a random subset of shards to "activate"
        all_shards = [shard for cluster in right_experts_final for shard in cluster]
        random.shuffle(all_shards)
        subset_shards = VGroup(*all_shards[:40]) # Activate 40 random shards
        self.play(
            LaggedStart(
                *[shard.animate.set_color(WHITE).set_fill(opacity=1) for shard in subset_shards],
                lag_ratio=0.05,
                run_time=3,
                rate_func=linear
            )
        )
        self.play(
            LaggedStart(
                *[shard.animate.set_color(GOLD).set_fill(opacity=0.8) for shard in subset_shards],
                lag_ratio=0.05,
                run_time=3,
                rate_func=linear
            )
        )
        self.wait(2)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 21.86
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
