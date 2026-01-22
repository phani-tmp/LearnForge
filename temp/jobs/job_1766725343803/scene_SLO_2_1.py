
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
                # Scene 2: Core Architecture Explained: Multi-Head Latent Attention (MLA) and Mixture-of-Experts (MoE) - Part 1
        # Setup the 3D Brain representation
        # We will simulate a 3D sphere of neurons using 2D dots with projection logic for a cleaner abstract look
        brain_group = VGroup()
        num_neurons = 150
        radius = 2.5
        # Create neurons (Dots) on a spherical surface
        for i in range(num_neurons):
            # Spherical coordinates
            phi = np.arccos(1 - 2 * (i + 0.5) / num_neurons)
            theta = np.pi * (1 + 5**0.5) * (i + 0.5)
            x = radius * np.sin(phi) * np.cos(theta)
            y = radius * np.sin(phi) * np.sin(theta)
            z = radius * np.cos(phi)
            # Create dot
            neuron = Dot(point=[x, y, 0], radius=0.06, color=BLUE_E)
            # Store z-depth for pseudo-3D effect if needed, though simple projection is fine here
            neuron.z_val = z 
            brain_group.add(neuron)
        brain_group.move_to(ORIGIN)
        # Setup Text Labels
        title_dense = Tex("Traditional Model: Dense", color=RED).to_edge(UP)
        title_moe = Tex("DeepSeek-V3: Mixture-of-Experts", color=TEAL).to_edge(UP)
        # Setup Comparison Stats
        stat_total = MathTex(r"671\text{B Total Parameters}", color=BLUE_B).scale(1.2)
        stat_active = MathTex(r"37\text{B Active Parameters}", color=TEAL).scale(1.2)
        stat_group = VGroup(stat_total, stat_active).arrange(DOWN, buff=0.5).to_edge(RIGHT)
        # --- ANIMATION SEQUENCE ---
        # 1. Intro: The Brain (0s - 4s)
        # Rotate the brain slowly throughout the scene
        self.play(
            Create(brain_group, lag_ratio=0.05),
            run_time=2,
            rate_func=smooth
        )
        # Start continuous rotation
        def rotate_brain(mob, dt):
            mob.rotate(0.2 * dt, axis=UP)
        brain_group.add_updater(rotate_brain)
        self.wait(2)
        # 2. Traditional Model: Dense Activation (4s - 10s)
        self.play(FadeIn(title_dense))
        # "Every single neuron fires" - Flash ALL neurons bright YELLOW/RED
        self.play(
            brain_group.animate.set_color(YELLOW),
            run_time=1.5,
            rate_func=linear
        )
        # Pulse effect
        self.play(
            brain_group.animate.scale(1.1).set_color(RED_B),
            run_time=1,
            rate_func=smooth
        )
        self.play(
            brain_group.animate.scale(1/1.1).set_color(YELLOW),
            run_time=1,
            rate_func=smooth
        )
        # Reset to base state
        self.play(
            brain_group.animate.set_color(BLUE_E),
            FadeOut(title_dense),
            run_time=1.5
        )
        # 3. DeepSeek-V3: MoE Transition (10s - 20s)
        self.play(FadeIn(title_moe))
        # Define clusters for "Experts"
        # We will light up random subsets of the group to simulate specific experts
        neurons_list = list(brain_group)
        # Simulation of data flowing through specific experts
        for _ in range(4): # Show 4 different tokens/activations
            # Pick a random cluster (approx 20 neurons)
            active_cluster = random.sample(neurons_list, 20)
            active_group = VGroup(*active_cluster)
            # Create connections (synapses) for these active neurons
            connections = VGroup()
            center_active = active_group.get_center()
            for n in active_cluster:
                l = Line(start=center_active, end=n.get_center(), stroke_width=1, stroke_opacity=0.5, color=TEAL)
                connections.add(l)
            # Activate
            self.play(
                active_group.animate.set_color(TEAL).scale(1.3),
                Create(connections),
                run_time=0.5,
                rate_func=smooth
            )
            self.wait(0.5)
            # Deactivate
            self.play(
                active_group.animate.set_color(BLUE_E).scale(1/1.3),
                FadeOut(connections),
                run_time=0.5,
                rate_func=smooth
            )
        # 4. Stats Comparison (20s - 26.42s)
        # Move brain to left to make room for text
        brain_group.remove_updater(rotate_brain) # Stop rotation to move safely
        self.play(
            brain_group.animate.scale(0.8).to_edge(LEFT),
            run_time=1.5
        )
        # Restart rotation
        brain_group.add_updater(rotate_brain)
        # Show statistics
        self.play(Write(stat_total), run_time=1.5)
        self.wait(0.5)
        # Emphasize the difference
        box = SurroundingRectangle(stat_active, color=TEAL, buff=0.2)
        self.play(
            TransformFromCopy(stat_total, stat_active),
            Create(box),
            run_time=2
        )
        self.wait(1.42) # Pad to reach exact timing
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 26.42
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
