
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
                # Setup the 3D Scene
        self.set_camera_orientation(phi=75 * DEGREES, theta=30 * DEGREES)
        # 1. Create the Neural Network Cloud (671B representation)
        # Generating a cloud of 3D dots to represent parameters
        # Using a VGroup for efficiency
        num_particles = 300
        dots = VGroup()
        for _ in range(num_particles):
            # Random distribution in a sphere-like volume
            x = random.uniform(-5, 5)
            y = random.uniform(-4, 4)
            z = random.uniform(-3, 3)
            dot = Dot3D(point=[x, y, z], radius=0.05, color=BLUE_E)
            dots.add(dot)
        # Animation: Fade in the massive cloud
        self.play(FadeIn(dots), run_time=3, rate_func=smooth)
        # 2. Text Overlay: "671 Billion Parameters"
        # Using fixed_in_frame_mobjects so text stays flat while camera moves
        param_text = MathTex(r"\text{671 Billion Parameters}", color=WHITE).scale(1.2)
        param_text.to_edge(UP)
        self.add_fixed_in_frame_mobjects(param_text)
        self.play(Write(param_text), run_time=2)
        # Camera Pan to show vastness
        self.begin_ambient_camera_rotation(rate=0.15)
        self.wait(3)
        # 3. Dense Model Visualization (Narrator: "activates every single neuron")
        # Flash all dots to bright white/red to show high cost
        dense_text = MathTex(r"\text{Dense Model: 100\% Activation}", color=RED).scale(1).to_edge(DOWN)
        self.add_fixed_in_frame_mobjects(dense_text)
        self.play(
            dots.animate.set_color(WHITE).scale(1.2),
            FadeIn(dense_text),
            run_time=2,
            rate_func=linear
        )
        self.wait(1)
        self.play(
            dots.animate.set_color(RED_E),
            run_time=2,
            rate_func=smooth
        )
        # 4. Transition to Mixture-of-Experts (MoE)
        # Organize dots into clusters (Experts)
        # We will color code subsets of the dots to represent "Experts"
        self.play(FadeOut(dense_text), run_time=1)
        moe_text = MathTex(r"\text{Mixture-of-Experts (MoE)}", color=TEAL).scale(1).to_edge(DOWN)
        self.add_fixed_in_frame_mobjects(moe_text)
        self.play(Write(moe_text), run_time=1)
        # Divide dots into groups (simulating experts)
        expert_colors = [TEAL, BLUE, GREEN, YELLOW, GOLD, MAROON]
        expert_groups = [VGroup() for _ in range(len(expert_colors))]
        # Assign dots to random experts
        for dot in dots:
            group_idx = random.randint(0, len(expert_colors) - 1)
            expert_groups[group_idx].add(dot)
        # Animate organization: Color the experts
        color_anims = []
        for i, group in enumerate(expert_groups):
            color_anims.append(group.animate.set_color(expert_colors[i]).scale(0.8)) # Scale down slightly
        self.play(*color_anims, run_time=3, rate_func=smooth)
        # 5. Efficiency Visualization (Narrator: "light on its feet")
        # Dim most experts, highlight only two (Active Experts)
        active_indices = [0, 3] # Arbitrary choice of active experts
        activation_anims = []
        for i, group in enumerate(expert_groups):
            if i in active_indices:
                # Active experts glow bright
                activation_anims.append(group.animate.set_color(YELLOW).set_opacity(1).scale(1.5))
            else:
                # Inactive experts fade back
                activation_anims.append(group.animate.set_color(GREY).set_opacity(0.1).scale(0.5))
        active_text = MathTex(r"\text{Active Parameters: } \approx 37\text{B}", color=YELLOW).next_to(moe_text, UP)
        self.add_fixed_in_frame_mobjects(active_text)
        self.play(
            *activation_anims,
            FadeIn(active_text),
            run_time=3,
            rate_func=smooth
        )
        # 6. Final Pan and Fade
        # Show the sparse activation path
        self.wait(4)
        # Stop rotation and fade out
        self.stop_ambient_camera_rotation()
        self.play(
            FadeOut(dots),
            FadeOut(param_text),
            FadeOut(moe_text),
            FadeOut(active_text),
            run_time=3
        )
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 27.908
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
