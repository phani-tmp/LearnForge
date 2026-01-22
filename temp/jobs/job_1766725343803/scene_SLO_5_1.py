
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
                # Scene 5: Efficient Training: The FP8 Mixed Precision Framework and Quantization - Part 1
        # Setup 3D Scene Camera
        self.set_camera_orientation(phi=75 * DEGREES, theta=30 * DEGREES)
        # --- 1. VISUALIZATION: MASSIVE NEURAL NETWORK (3D) ---
        # Creating a stylized 3D network to represent the 671B parameters
        nodes = VGroup()
        edges = VGroup()
        np.random.seed(42) # For reproducibility
        # Create core nodes
        for _ in range(60):
            # Random position in a sphere
            u = np.random.uniform(0, 1)
            v = np.random.uniform(0, 1)
            theta = 2 * np.pi * u
            phi = np.arccos(2 * v - 1)
            r = 3.5 * np.cbrt(np.random.uniform(0, 1))
            x = r * np.sin(phi) * np.cos(theta)
            y = r * np.sin(phi) * np.sin(theta)
            z = r * np.cos(phi)
            # Using Dot3D for performance in 3D scenes, acting as nodes
            node = Dot3D(point=[x, y, z], radius=0.08, color=BLUE)
            nodes.add(node)
        # Create connections (edges)
        node_list = list(nodes)
        for _ in range(90):
            n1 = node_list[np.random.randint(0, len(node_list))]
            n2 = node_list[np.random.randint(0, len(node_list))]
            # Avoid self-loops
            if n1 != n2:
                edge = Line(start=n1.get_center(), end=n2.get_center(), color=TEAL_E, stroke_opacity=0.3, stroke_width=1)
                edges.add(edge)
        network_group = VGroup(edges, nodes)
        # Animation: Fade in the network
        self.play(FadeIn(network_group), run_time=2)
        # Start ambient rotation to make it feel "alive" and 3D
        self.begin_ambient_camera_rotation(rate=0.15)
        self.wait(2)
        # --- 2. THE PROBLEM: COST & MEMORY NIGHTMARE ---
        # We use fixed_in_frame_mobjects for UI elements so they don't rotate with the camera
        # Labels
        cost_label = MathTex(r"\text{Training Cost}", color=RED).scale(0.8)
        mem_label = MathTex(r"\text{VRAM Usage}", color=RED).scale(0.8)
        # Values (Decimal Numbers)
        cost_val = DecimalNumber(0, unit="M", num_decimal_places=1, color=RED).scale(0.8)
        mem_val = DecimalNumber(0, unit="GB", num_decimal_places=0, color=RED).scale(0.8)
        # Grouping for layout
        cost_group = VGroup(cost_label, cost_val).arrange(DOWN, buff=0.2)
        mem_group = VGroup(mem_label, mem_val).arrange(DOWN, buff=0.2)
        stats_group = VGroup(cost_group, mem_group).arrange(RIGHT, buff=2.0)
        stats_group.to_corner(UL, buff=1.0)
        # Add UI to fixed frame
        self.add_fixed_in_frame_mobjects(stats_group)
        self.play(Write(stats_group), run_time=1)
        # Animate counters skyrocketing (The "Nightmare")
        self.play(
            ChangeDecimalToValue(cost_val, 50.0), # $50M placeholder
            ChangeDecimalToValue(mem_val, 900),   # 900GB placeholder
            network_group.animate.set_color(RED_B), # Network turns red/stressed
            rate_func=linear,
            run_time=4
        )
        self.wait(1)
        # --- 3. THE SOLUTION: FP8 MIXED PRECISION ---
        # The Solution Text
        fp8_text = MathTex(r"\textbf{FP8 Mixed Precision}", color=YELLOW).scale(1.5)
        fp8_sub = MathTex(r"\text{Quantization}", color=YELLOW_B).scale(1.0)
        solution_group = VGroup(fp8_text, fp8_sub).arrange(DOWN)
        solution_group.set_stroke(black, 5, background=True) # Outline for readability against 3D bg
        self.add_fixed_in_frame_mobjects(solution_group)
        # Animate Text Appearance
        self.play(
            FadeIn(solution_group, shift=UP),
            run_time=1.5
        )
        # --- 4. THE IMPACT: SMASHING COSTS, KEEPING INTELLIGENCE ---
        # Reduce costs drastically
        new_cost = 5.5 # Much lower
        new_mem = 250  # Much lower
        # Network recovers to a "healthy" bright state (Gold/Blue)
        self.play(
            # Counters drop
            ChangeDecimalToValue(cost_val, new_cost),
            ChangeDecimalToValue(mem_val, new_mem),
            # Colors change to green to indicate efficiency
            cost_val.animate.set_color(GREEN),
            mem_val.animate.set_color(GREEN),
            cost_label.animate.set_color(GREEN),
            mem_label.animate.set_color(GREEN),
            # Network glows bright Gold/Blue (Intelligence preserved)
            network_group.animate.set_color_by_gradient(BLUE, GOLD),
            # Solution text emphasizes
            solution_group.animate.scale(1.1),
            rate_func=smooth,
            run_time=3
        )
        # Move solution text to corner to show the clean network
        self.play(
            solution_group.animate.to_corner(DR).scale(0.7),
            run_time=1.5
        )
        # Final beauty shot of the efficient network
        self.stop_ambient_camera_rotation()
        self.play(
            self.camera.animate.set_theta(70 * DEGREES),
            network_group.animate.scale(1.1),
            run_time=4
        )
        # Clean up for next scene
        self.play(
            FadeOut(stats_group),
            FadeOut(solution_group),
            FadeOut(network_group),
            run_time=1.364
        )
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 22.364
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
