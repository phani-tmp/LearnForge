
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
                # Create the grid of experts (Neural Network)
        rows = 6
        cols = 10
        experts = VGroup()
        expert_radius = 0.15
        grid_spacing = 0.8
        # Create the grid nodes
        for i in range(rows):
            for j in range(cols):
                expert = Circle(radius=expert_radius, color=BLUE_A, fill_opacity=0.3)
                # Position centered
                x_pos = (j - (cols-1)/2) * grid_spacing
                y_pos = (i - (rows-1)/2) * grid_spacing
                expert.move_to(RIGHT * x_pos + UP * y_pos)
                experts.add(expert)
        # Define specific "popular" experts that will get overwhelmed
        # Indices selected to be somewhat central but scattered
        target_indices = [14, 25, 32, 47]
        popular_experts = VGroup(*[experts[k] for k in target_indices])
        idle_experts = VGroup(*[experts[k] for k in range(len(experts)) if k not in target_indices])
        # Title and labels
        title = MathTex(r"\text{Mixture-of-Experts (MoE) Architecture}").to_edge(UP)
        token_label = MathTex(r"\text{Tokens (Data)}").scale(0.8).to_edge(LEFT).shift(DOWN)
        # 1. Setup Scene (approx 4s)
        self.play(Create(experts), run_time=3, rate_func=smooth)
        self.play(Write(title), run_time=1)
        # 2. Token Swarm Logic (approx 8s)
        # Create a swarm of tokens moving from left to the specific target nodes
        tokens = VGroup()
        swarm_animations = []
        num_tokens = 60
        for k in range(num_tokens):
            token = Dot(radius=0.05, color=YELLOW)
            # Start position: Left side of screen, random height
            start_pos = LEFT * 7 + UP * np.random.uniform(-3, 3)
            token.move_to(start_pos)
            tokens.add(token)
            # Target: One of the popular experts
            target_expert = popular_experts[k % len(popular_experts)]
            # Add slight jitter to target so they don't perfectly overlap
            target_pos = target_expert.get_center() + np.random.uniform(-0.1, 0.1, 3)
            # Create movement animation
            # Stagger the start times effectively by adding to a LaggedStart or similar, 
            # but here we construct a list of animations with delays implicitly via AnimationGroup or manual timing
            # Since we need inner logic only, we will play them in batches.
            swarm_animations.append(
                token.animate(run_time=3, rate_func=linear).move_to(target_pos)
            )
        self.add(tokens)
        self.play(FadeIn(token_label), run_time=1)
        # Play the swarm movement. 
        # We use LaggedStart to simulate a stream.
        self.play(
            LaggedStart(*swarm_animations, lag_ratio=0.05),
            run_time=7,
            rate_func=linear
        )
        # 3. Overload & Routing Collapse (approx 6s)
        # Popular experts glow RED and pulse, others fade
        overload_text = MathTex(r"\text{Routing Collapse}").scale(1.2).set_color(RED)
        overload_text.move_to(DOWN * 3)
        self.play(
            # Turn popular experts red and larger
            popular_experts.animate.set_color(RED).set_fill(RED, opacity=0.8).scale(1.5),
            # Dim the idle experts
            idle_experts.animate.set_color(GREY).set_fill(opacity=0.1),
            # Fade out tokens as they are "processed" (absorbed)
            FadeOut(tokens),
            run_time=2,
            rate_func=smooth
        )
        # Pulse animation for the overwhelmed nodes
        self.play(
            popular_experts.animate.scale(1.2),
            run_time=0.5,
            rate_func=smooth
        )
        self.play(
            popular_experts.animate.scale(1/1.2),
            run_time=0.5,
            rate_func=smooth
        )
        self.play(
            popular_experts.animate.scale(1.2),
            run_time=0.5,
            rate_func=smooth
        )
        self.play(
            popular_experts.animate.scale(1/1.2),
            Write(overload_text),
            run_time=1.5,
            rate_func=smooth
        )
        # 4. Conclusion/Hold (approx 5.66s)
        # Show the bottleneck visually with arrows
        arrows = VGroup()
        for expert in popular_experts:
            # Create arrows pointing into the red nodes
            for direction in [LEFT, UL, DL]:
                arr = Arrow(
                    start=expert.get_center() + direction * 1.5,
                    end=expert.get_center(),
                    buff=0.2,
                    color=RED_A,
                    max_tip_length_to_length_ratio=0.15
                )
                arrows.add(arr)
        formula = MathTex(r"\text{Load} \gg \text{Capacity}").next_to(overload_text, DOWN)
        self.play(Create(arrows), run_time=2, rate_func=smooth)
        self.play(Write(formula), run_time=2, rate_func=smooth)
        self.wait(1.66)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 23.66
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
