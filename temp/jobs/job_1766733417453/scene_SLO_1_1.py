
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
                # Scene 1: The Big Picture: Introduction to DeepSeek-V3 - Part 1
        # 1. VISUALIZATION OF THE NETWORK (The "Digital Brain")
        # Create a cluster of nodes to represent the neural network
        nodes = VGroup()
        connections = VGroup()
        # Parameters for the brain visualization
        num_nodes = 40
        radius = 2.5
        # Generate nodes in a circular cloud (simulating 3D projection)
        np.random.seed(42) # For reproducibility
        node_positions = []
        for _ in range(num_nodes):
            r = np.sqrt(np.random.uniform(0, 1)) * radius
            theta = np.random.uniform(0, 2 * PI)
            pos = np.array([r * np.cos(theta), r * np.sin(theta), 0])
            node_positions.append(pos)
            # Color nodes to hint at "Mixture of Experts" (Blue and Teal)
            color = BLUE if np.random.random() > 0.5 else TEAL
            dot = Dot(point=pos, radius=0.08, color=color)
            dot.set_opacity(0.8)
            nodes.add(dot)
        # Create connections between nearby nodes
        for i in range(num_nodes):
            for j in range(i + 1, num_nodes):
                dist = np.linalg.norm(node_positions[i] - node_positions[j])
                if dist < 1.2: # Only connect close nodes
                    line = Line(
                        node_positions[i], 
                        node_positions[j], 
                        stroke_width=1, 
                        stroke_opacity=0.4,
                        color=BLUE_E
                    )
                    connections.add(line)
        brain_group = VGroup(connections, nodes)
        brain_group.move_to(ORIGIN)
        # Animation: Create the brain
        self.play(
            Create(connections, run_time=2, rate_func=linear),
            FadeIn(nodes, run_time=2),
        )
        # Rotate the brain slowly to show complexity
        self.play(
            Rotate(brain_group, angle=PI/4, about_point=ORIGIN, rate_func=smooth),
            run_time=2
        )
        # 2. TEXT OVERLAY: PARAMETERS
        param_text = MathTex(r"671 \text{ Billion Parameters}", font_size=60)
        param_text.set_color_by_gradient(BLUE, TEAL)
        param_text.next_to(brain_group, DOWN)
        # Highlight the "Twist" - MoE architecture hint
        moe_text = MathTex(r"\text{Mixture-of-Experts (MoE)}", font_size=36, color=GREY_B)
        moe_text.next_to(param_text, DOWN)
        self.play(Write(param_text))
        self.play(FadeIn(moe_text, shift=UP))
        self.wait(1)
        # 3. SPLIT SCREEN: DEEPSEEK VS OTHERS
        # Group current elements to transform or fade
        intro_group = VGroup(brain_group, param_text, moe_text)
        # Create Logo Proxies (Geometric abstractions)
        # DeepSeek (Left Side) - Stylized 'D' or Hexagon
        ds_logo_bg = RegularPolygon(n=6, color=BLUE, fill_opacity=0.2).scale(1.5)
        ds_logo_text = MathTex(r"\text{DeepSeek-V3}", color=BLUE).move_to(ds_logo_bg)
        ds_group = VGroup(ds_logo_bg, ds_logo_text)
        ds_group.to_edge(LEFT, buff=1.5)
        # Competitors (Right Side) - GPT-4o / Claude representations
        # GPT-4o (Hexagon/Spiral style)
        gpt_logo = RegularPolygon(n=6, color=GREY, fill_opacity=0.2).scale(1.2)
        gpt_text = MathTex(r"\text{GPT-4o}", font_size=36, color=WHITE).move_to(gpt_logo)
        gpt_group = VGroup(gpt_logo, gpt_text)
        # Claude (Circle style)
        claude_logo = Circle(color=GREY_B, fill_opacity=0.2).scale(1.2)
        claude_text = MathTex(r"\text{Claude}", font_size=36, color=WHITE).move_to(claude_logo)
        claude_group = VGroup(claude_logo, claude_text)
        competitors_group = VGroup(gpt_group, claude_group).arrange(DOWN, buff=0.5)
        competitors_group.to_edge(RIGHT, buff=1.5)
        # VS Bolt (Middle)
        bolt_coords = [
            [-0.5, 1, 0], [0.2, 0.2, 0], [0.8, 1.2, 0], 
            [0.5, -1, 0], [-0.2, -0.2, 0], [-0.8, -1.2, 0]
        ]
        vs_bolt = Polygon(*bolt_coords, color=YELLOW, fill_opacity=1, stroke_width=2)
        vs_bolt.scale(0.8)
        vs_text = MathTex(r"\text{VS}", color=BLACK, font_size=36).move_to(vs_bolt)
        vs_group = VGroup(vs_bolt, vs_text)
        # Transition: Transform brain into DeepSeek logo, fade in others
        self.play(
            ReplacementTransform(intro_group, ds_group),
            FadeIn(competitors_group, shift=LEFT),
            FadeIn(vs_group, scale=0.5),
            run_time=2
        )
        # 4. ATTRIBUTES COMPARISON (Open vs Closed)
        # Labels
        open_label = MathTex(r"\text{Open Source}", color=GREEN).next_to(ds_group, DOWN)
        closed_label = MathTex(r"\text{Closed Source}", color=RED).next_to(competitors_group, DOWN)
        # Cost/Efficiency Symbols
        cost_text = MathTex(r"\text{Training Cost: } \downarrow", color=GOLD)
        cost_text.next_to(open_label, DOWN)
        self.play(
            Write(open_label),
            Write(closed_label),
            run_time=1.5
        )
        # Emphasize the "Shockingly Cheap" aspect
        self.play(
            ds_group.animate.scale(1.1),
            Flash(ds_group, color=BLUE, line_length=0.2),
            FadeIn(cost_text, shift=UP),
            run_time=2
        )
        self.wait(2) # Hold for narration "shockingly cheap to train"
        # Cleanup for smooth transition to next scene
        self.play(
            FadeOut(ds_group),
            FadeOut(competitors_group),
            FadeOut(vs_group),
            FadeOut(open_label),
            FadeOut(closed_label),
            FadeOut(cost_text),
            run_time=1
        )
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 26.324
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
