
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
                # Scene 2: The Architecture: DeepSeekMoE and Mixture-of-Experts - Part 1
        # 1. Setup the Dense Neural Network (Abstract Representation)
        # We create a dense network to represent the 671B parameters.
        layers = 5
        nodes_per_layer = 8
        layer_spacing = 1.5
        node_spacing = 0.6
        nodes = VGroup()
        edges = VGroup()
        # Create Nodes
        for i in range(layers):
            layer_group = VGroup()
            for j in range(nodes_per_layer):
                node = Circle(radius=0.08, color=BLUE, fill_opacity=0.5)
                # ORIGIN the layers
                x = (i - (layers - 1) / 2) * layer_spacing
                y = (j - (nodes_per_layer - 1) / 2) * node_spacing
                node.move_to([x, y, 0])
                layer_group.add(node)
            nodes.add(layer_group)
        # Create Dense Connections (All-to-All between layers)
        for i in range(layers - 1):
            for n1 in nodes[i]:
                for n2 in nodes[i + 1]:
                    edge = Line(n1.get_center(), n2.get_center(), stroke_width=0.5, stroke_opacity=0.3, color=GREY)
                    edges.add(edge)
        # Group the network and apply a slight 3D perspective rotation
        network = VGroup(edges, nodes)
        network.rotate(PI / 6, axis=UP) # Give it a 3D depth look
        network.scale(1.2)
        network.move_to(ORIGIN)
        # 2. Text Elements
        param_text = MathTex(r"671 \text{ Billion Parameters}", font_size=48).to_edge(UP)
        dense_label = MathTex(r"\text{Dense Model: All Parameters Active}", font_size=36, color=YELLOW).next_to(param_text, DOWN)
        slow_text = MathTex(r"\text{High Compute Cost \& Latency}", font_size=42, color=RED).to_edge(DOWN, buff=1.0)
        # 3. The "Weight/Anchor" Graphic
        anchor_stem = Line(ORIGIN, UP * 1, color=GREY, stroke_width=4)
        anchor_base = Arc(radius=1, start_angle=PI, angle=PI, color=GREY, stroke_width=4)
        anchor_weight = VGroup(anchor_stem, anchor_base).rotate(PI) # Flip to look like anchor
        weight_box = Square(side_length=1.5, color=GREY, fill_opacity=0.8, fill_color=DARK_GREY)
        weight_label = MathTex(r"\text{Load}", font_size=24).move_to(weight_box)
        heavy_weight = VGroup(weight_box, weight_label).next_to(network, DOWN, buff=0)
        chain = Line(network.get_bottom(), heavy_weight.get_top(), color=WHITE, stroke_width=3)
        weight_group = VGroup(chain, heavy_weight)
        weight_group.set_opacity(0) # Hidden initially
        # --- ANIMATION SEQUENCE (approx 27.5s) ---
        # Segment 1: Intro Scale (0-6s)
        # "To understand DeepSeek-V3, we first have to look at the sheer scale..."
        self.play(
            FadeIn(network, shift=UP),
            Write(param_text),
            run_time=2.5
        )
        self.wait(3.5)
        # Segment 2: Density Activation (6-13s)
        # "In a traditional dense model, every single one of those parameters would fire..."
        self.play(
            FadeIn(dense_label),
            edges.animate.set_color(YELLOW).set_opacity(0.8).set_stroke(width=1.5),
            nodes.animate.set_color(WHITE).set_fill(YELLOW, opacity=1),
            run_time=2,
            rate_func=linear
        )
        # Pulse effect to show intense calculation
        self.play(
            network.animate.scale(1.05),
            run_time=0.5,
            rate_func=smooth
        )
        self.play(
            network.animate.scale(1/1.05),
            run_time=0.5,
            rate_func=smooth
        )
        self.wait(4)
        # Segment 3: Overheating (13-20s)
        # "That requires an immense amount of computing power..."
        # Turn Red to symbolize heat/cost
        self.play(
            edges.animate.set_color(RED).set_opacity(0.6),
            nodes.animate.set_color(RED_E).set_fill(RED, opacity=1),
            ReplacementTransform(dense_label, slow_text),
            run_time=2.5
        )
        # Add a "heat haze" wiggle or glow
        heat_glow = network.copy().set_color(RED).set_opacity(0.2).scale(1.1)
        self.play(
            FadeIn(heat_glow),
            Wiggle(network, rotation_angle=0.02 * TAU, run_time=2.5),
            rate_func=linear
        )
        self.wait(2)
        # Segment 4: The Weight/Drag (20-27.5s)
        # "DeepSeek needed a way to keep this massive intelligence but make it agile."
        # Show the weight appearing and dragging the network down
        weight_group.move_to(network.get_bottom() + DOWN*0.5)
        weight_group.set_opacity(1)
        self.play(
            FadeIn(weight_group, shift=DOWN),
            run_time=1.5
        )
        # Dragging down animation
        self.play(
            VGroup(network, heat_glow).animate.shift(DOWN * 1.5),
            weight_group.animate.shift(DOWN * 1.5),
            param_text.animate.set_opacity(0.5), # Fade title slightly
            run_time=3.5,
            rate_func=smooth
        )
        self.wait(2.5) # Final pause for narration to finish
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 27.548
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
