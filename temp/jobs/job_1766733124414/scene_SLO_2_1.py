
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
                # Create the neurons (dots) representing the dense model
        # Using a random circular distribution
        num_neurons = 100
        dense_neurons = VGroup()
        for _ in range(num_neurons):
            # Polar coordinates for circular distribution
            r = np.sqrt(np.random.uniform(0, 1)) * 2.2  # Radius up to 2.2
            theta = np.random.uniform(0, 2 * PI)
            x = r * np.cos(theta)
            y = r * np.sin(theta)
            dense_neurons.add(Dot(point=np.array([x, y, 0]), radius=0.06, color=GREY_A))
        # Create connections (synapses)
        edges = VGroup()
        # Connect neurons that are close to each other to form a web
        neuron_centers = [n.get_center() for n in dense_neurons]
        for i in range(num_neurons):
            for j in range(i + 1, num_neurons):
                dist = np.linalg.norm(neuron_centers[i] - neuron_centers[j])
                if dist < 0.6:  # Only connect close neighbors
                    edges.add(Line(neuron_centers[i], neuron_centers[j], stroke_width=0.5, stroke_opacity=0.3, color=GREY_B))
        brain_model = VGroup(edges, dense_neurons)
        brain_model.move_to(ORIGIN)
        # 1. Show the Massive Brain
        # Narration: "Imagine a massive brain with 671 billion neurons."
        self.play(
            FadeIn(dense_neurons, shift=scale(0.5)),
            Create(edges, run_time=2, rate_func=smooth),
        )
        # Label for parameter count
        param_text = MathTex(r"671 \times 10^9 \text{ Parameters}", color=WHITE).to_edge(UP)
        self.play(Write(param_text, run_time=1))
        # 2. The Problem: Activation
        # Narration: "If every single neuron fired for every single word..."
        # Animate the brain heating up/firing (turning Red/Orange) and pulsing
        self.play(
            dense_neurons.animate.set_color(RED),
            edges.animate.set_color(ORANGE),
            brain_model.animate.scale(1.1),
            run_time=2,
            rate_func=smooth
        )
        self.play(brain_model.animate.scale(1/1.1), run_time=1, rate_func=smooth)
        # Narration: "...the system would be incredibly slow and expensive."
        slow_text = MathTex(r"\text{Slow \& Expensive}", color=RED).next_to(brain_model, DOWN)
        self.play(FadeIn(slow_text, shift=UP), run_time=1)
        self.wait(1)
        # 3. The Solution: Splitting into Experts
        # Narration: "DeepSeek-V3 solves this using a 'Mixture-of-Experts' architecture..."
        # Prepare the split
        # We will divide the 100 neurons into 4 groups of 25
        expert_groups = VGroup()
        colors = [BLUE, GREEN, YELLOW, TEAL]
        positions = [UL * 2, UR * 2, DL * 2, DR * 2]
        # Remove edges for the split cleanly
        self.play(
            FadeOut(edges),
            FadeOut(slow_text),
            FadeOut(param_text),
            run_time=1
        )
        # Logic to transform dense cloud into 4 clusters
        animations = []
        expert_labels = VGroup()
        for i in range(4):
            # Slice the neurons
            start_idx = i * 25
            end_idx = (i + 1) * 25
            sub_group = dense_neurons[start_idx:end_idx]
            # Target group structure
            target_cluster = VGroup()
            for _ in range(25):
                # Create a tighter cluster for the expert
                r_exp = np.sqrt(np.random.uniform(0, 1)) * 1.0
                theta_exp = np.random.uniform(0, 2 * PI)
                x_exp = r_exp * np.cos(theta_exp)
                y_exp = r_exp * np.sin(theta_exp)
                dot = Dot(point=np.array([x_exp, y_exp, 0]) + positions[i], radius=0.08, color=colors[i])
                target_cluster.add(dot)
            # Animate the neurons moving to their expert cluster
            animations.append(ReplacementTransform(sub_group, target_cluster))
            expert_groups.add(target_cluster)
        # MoE Title
        moe_title = MathTex(r"\text{Mixture-of-Experts (MoE)}", font_size=48).to_edge(UP)
        self.play(
            *animations,
            Write(moe_title),
            run_time=3,
            rate_func=smooth
        )
        # 4. Highlight Specialization
        # Narration: "...where the brain is divided into specialized clusters."
        # Pulse the experts sequentially to show they are distinct
        self.play(
            expert_groups[0].animate.scale(1.2).set_color(BLUE_A),
            rate_func=smooth, run_time=0.5
        )
        self.play(
            expert_groups[0].animate.scale(1/1.2).set_color(BLUE),
            expert_groups[1].animate.scale(1.2).set_color(GREEN_A),
            rate_func=smooth, run_time=0.5
        )
        self.play(
            expert_groups[1].animate.scale(1/1.2).set_color(GREEN),
            expert_groups[2].animate.scale(1.2).set_color(YELLOW_A),
            rate_func=smooth, run_time=0.5
        )
        self.play(
            expert_groups[2].animate.scale(1/1.2).set_color(YELLOW),
            expert_groups[3].animate.scale(1.2).set_color(TEAL_A),
            rate_func=smooth, run_time=0.5
        )
        self.play(
            expert_groups[3].animate.scale(1/1.2).set_color(TEAL),
            run_time=0.5
        )
        # Final hold to fill time
        self.wait(2)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 19.772
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
