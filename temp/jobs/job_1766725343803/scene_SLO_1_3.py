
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
                # Scene 1: Introduction to DeepSeek-V3: High Performance at Low Cost - Part 3
        # Theme: Load Balancing (Mixture of Experts) and Traffic Flow Metaphor
        # 1. SETUP OBJECTS
        # Create 8 "Experts" represented as vertical bars (Rectangles)
        num_experts = 8
        expert_width = 0.8
        spacing = 0.3
        total_width = (num_experts * expert_width) + ((num_experts - 1) * spacing)
        # Initial Group (Imbalanced)
        experts = VGroup()
        for i in range(num_experts):
            # Default idle expert
            rect = Rectangle(width=expert_width, height=1.0, color=GREY, fill_opacity=0.5)
            rect.set_stroke(GREY_A, width=2)
            experts.add(rect)
        experts.arrange(RIGHT, buff=spacing)
        experts.move_to(DOWN * 1)
        # The "Overloaded" Expert (Index 2)
        overloaded_expert = experts[2]
        overloaded_expert.stretch_to_fit_height(5.5)
        overloaded_expert.set_fill(RED, opacity=0.9)
        overloaded_expert.set_stroke(RED_A, width=4)
        overloaded_expert.align_to(experts[0], DOWN) # Align bottoms
        # Labels
        label_imbalance = MathTex(r"\text{Standard MoE: Load Imbalance}", color=RED)
        label_imbalance.to_edge(UP, buff=1)
        label_balanced = MathTex(r"\text{DeepSeek Strategy: } \mathcal{L}_{aux} \approx 0", color=TEAL)
        label_balanced.to_edge(UP, buff=1)
        # 2. ANIMATION: SHOW IMBALANCE (0s - 6s)
        self.play(FadeIn(experts, lag_ratio=0.1), Write(label_imbalance), run_time=2)
        # Pulse the red bar to show stress
        self.play(
            overloaded_expert.animate(rate_func=linear).set_fill(opacity=1.0),
            run_time=0.5
        )
        self.play(
            overloaded_expert.animate(rate_func=linear).set_fill(opacity=0.8),
            run_time=0.5
        )
        # Add "Workload" particles piling up on the red bar
        particles = VGroup()
        for _ in range(10):
            d = Dot(color=YELLOW, radius=0.08)
            d.move_to(overloaded_expert.get_top() + UP * 0.5 + RIGHT * (np.random.random() - 0.5) * 0.5)
            particles.add(d)
        self.play(FadeIn(particles, shift=DOWN), run_time=1.5)
        self.wait(1.5)
        # 3. ANIMATION: THE TRANSITION / BALANCING (6s - 14s)
        # Narration: "DeepSeek invented an 'auxiliary-loss-free' strategy..."
        # Create Target State (Balanced)
        balanced_experts = VGroup()
        for i in range(num_experts):
            # Target: All medium height, Teal/Blue glowing
            rect = Rectangle(width=expert_width, height=3.5, color=TEAL, fill_opacity=0.7)
            rect.set_stroke(BLUE, width=3)
            balanced_experts.add(rect)
        balanced_experts.arrange(RIGHT, buff=spacing)
        balanced_experts.move_to(DOWN * 0.5)
        balanced_experts.align_to(experts[0], DOWN) # Keep ground alignment
        # Transformation
        self.play(
            FadeOut(particles),
            ReplacementTransform(label_imbalance, label_balanced),
            ReplacementTransform(experts, balanced_experts),
            run_time=3,
            rate_func=smooth
        )
        # Add a "Glow" effect to show efficiency
        glow_rects = balanced_experts.copy()
        glow_rects.set_stroke(YELLOW, width=1, opacity=0.5)
        glow_rects.set_fill(opacity=0)
        self.play(
            Create(glow_rects),
            balanced_experts.animate.set_fill(BLUE, opacity=0.8),
            run_time=2
        )
        self.play(FadeOut(glow_rects), run_time=1)
        # 4. ANIMATION: TRAFFIC METAPHOR (14s - 24.5s)
        # Narration: "It’s perfect coordination without the bureaucracy."
        # Rotate bars to become horizontal "lanes"
        lanes = VGroup()
        for i in range(num_experts):
            line = Line(LEFT * 6, RIGHT * 6, color=BLUE_D, stroke_width=2)
            line.shift(UP * 2.5 + DOWN * i * 0.6) # Spread vertically
            lanes.add(line)
        # Transform bars into lanes (Abstract transition)
        self.play(
            ReplacementTransform(balanced_experts, lanes),
            FadeOut(label_balanced),
            run_time=2,
            rate_func=smooth
        )
        # Traffic flow (dots moving smoothly)
        packets = VGroup()
        for i in range(num_experts):
            # Create multiple packets per lane
            for j in range(3):
                p = Dot(color=YELLOW, radius=0.06)
                # Stagger starting positions
                start_x = -6 - (j * 2) - (i * 0.3)
                p.move_to(RIGHT * start_x + UP * 2.5 + DOWN * i * 0.6)
                packets.add(p)
        self.add(packets)
        # Define updater for flow
        def flow_updater(mob, dt):
            speed = 4
            mob.shift(RIGHT * speed * dt)
            # Loop back if off screen
            if mob.get_center()[0] > 7:
                mob.shift(LEFT * 14)
        for p in packets:
            p.add_updater(flow_updater)
        # Display text for the metaphor
        metaphor_text = MathTex(r"\text{Non-Blocking Flow}", color=WHITE)
        metaphor_text.to_edge(DOWN, buff=1)
        self.play(Write(metaphor_text), run_time=1.5)
        # Let the traffic flow
        self.wait(6)
        # Cleanup updaters before ending scene to avoid errors
        for p in packets:
            p.remove_updater(flow_updater)
        self.play(FadeOut(packets), FadeOut(lanes), FadeOut(metaphor_text), run_time=1)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 24.548
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
