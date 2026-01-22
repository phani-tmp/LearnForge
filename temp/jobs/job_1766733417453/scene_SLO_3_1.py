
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
                # Setup - 2D Simulation of 3D stack for visual clarity and performance
        # Scene 3: Efficient Thinking: Multi-Head Latent Attention (MLA) - Part 1
        # 1. SETUP THE BRAIN (NEURAL NETWORK)
        layers = [3, 4, 4, 2]
        nodes = VGroup()
        edges = VGroup()
        x_spacing = 1.5
        y_spacing = 0.8
        # Create nodes
        for i, layer_size in enumerate(layers):
            layer_nodes = VGroup()
            for j in range(layer_size):
                node = Circle(radius=0.15, color=BLUE, fill_opacity=0.5)
                node.move_to(RIGHT * (i * x_spacing - 2.5) + UP * ((j - layer_size / 2) * y_spacing + 0.5))
                layer_nodes.add(node)
            nodes.add(layer_nodes)
        # Create edges
        for i in range(len(layers) - 1):
            for node_a in nodes[i]:
                for node_b in nodes[i + 1]:
                    edge = Line(node_a.get_center(), node_b.get_center(), stroke_width=1, stroke_opacity=0.3, color=GREY)
                    edges.add(edge)
        brain = VGroup(edges, nodes).scale(0.8).to_edge(LEFT, buff=1.0)
        # 2. SETUP THE MEMORY BAR
        mem_label = MathTex(r"\text{GPU Memory Usage}").scale(0.6)
        mem_frame = Rectangle(width=4, height=0.5, color=WHITE)
        mem_fill = Rectangle(width=0.01, height=0.5, fill_opacity=1, color=GREEN).align_to(mem_frame, LEFT)
        mem_group = VGroup(mem_label, mem_frame, mem_fill).arrange(DOWN, buff=0.2).to_edge(UR, buff=1.0)
        mem_tracker = ValueTracker(0)
        # Updater for memory bar
        def update_mem_bar(mob):
            val = mem_tracker.get_value()
            new_width = (val / 100.0) * 4
            mob.stretch_to_fit_width(max(0.01, new_width), about_edge=LEFT)
            # Color transition: Green -> Yellow -> Red
            if val < 50:
                mob.set_color(interpolate_color(GREEN, YELLOW, val / 50))
            else:
                mob.set_color(interpolate_color(YELLOW, RED, (val - 50) / 50))
        mem_fill.add_updater(update_mem_bar)
        # 3. SETUP THE "INDEX CARDS" (KV CACHE)
        # We will generate these dynamically
        card_start_pos = brain.get_right() + RIGHT * 0.5 + DOWN * 1.5
        kv_label = MathTex(r"\text{KV Cache (History)}").scale(0.6).next_to(card_start_pos, UP, buff=3.0).shift(RIGHT*1.5)
        # ANIMATION SEQUENCE
        # Phase 1: Intro (0s - 4s)
        self.play(
            FadeIn(brain),
            Create(mem_group),
            Write(kv_label),
            run_time=3
        )
        # Phase 2: Processing and Stacking (4s - 24s)
        # Create a stream of "tokens" entering the brain and "cards" stacking up
        cards = VGroup()
        input_words = ["The", "quick", "brown", "fox", "jumps", "over", "the", "lazy", "dog", 
                       "and", "runs", "far", "away", "into", "the", "deep", "forest"]
        # Calculate timing per step to fill ~20 seconds
        step_time = 20.0 / len(input_words)
        for i, word in enumerate(input_words):
            # 1. Input Token Animation
            token = MathTex(r"\text{" + word + "}").scale(0.5).set_color(TEAL)
            token.move_to(brain.get_left() + LEFT * 1.5)
            # 2. Card Creation (The "Index Card")
            # Stylized 3D-ish rectangle
            card = Rectangle(width=1.2, height=0.8, color=BLUE_C, fill_opacity=0.8)
            # Stack them with an offset to simulate 3D pile growing
            offset_vec = (UP * 0.15) + (RIGHT * 0.05)
            target_pos = card_start_pos + (offset_vec * i)
            card.move_to(brain.get_right()) # Spawn at brain output
            # Animate: Token enters -> Brain Flashes -> Card flies to stack -> Memory goes up
            self.play(
                token.animate(rate_func=linear).move_to(brain.get_center()),
                run_time=step_time * 0.3
            )
            # Flash brain edges randomly
            random_edges = VGroup(*[edges[k] for k in range(0, len(edges), 2)])
            self.play(
                FadeOut(token),
                random_edges.animate.set_color(YELLOW),
                run_time=step_time * 0.2
            )
            # Card moves to stack and memory increases
            current_mem = (i + 1) / len(input_words) * 100
            self.play(
                random_edges.animate.set_color(GREY),
                Create(card),
                card.animate(rate_func=smooth).move_to(target_pos),
                mem_tracker.animate.set_value(current_mem),
                run_time=step_time * 0.5
            )
            cards.add(card)
        # Phase 3: The Bottleneck (24s - 29s)
        # Memory is full (Red), Text overlay
        warning_text = MathTex(r"\text{Standard Attention (MHA)}").scale(1).set_color(RED)
        warning_sub = MathTex(r"\text{High Memory Cost}").scale(0.8).set_color(WHITE)
        warning_group = VGroup(warning_text, warning_sub).arrange(DOWN).move_to(UP * 2 + RIGHT * 2)
        # Add a background rectangle to make text pop over the stack
        bg_rect = SurroundingRectangleangle(warning_group, color=BLACK, fill_opacity=0.8)
        self.play(
            mem_tracker.animate.set_value(100), # Force to max
            FadeIn(bg_rect),
            Write(warning_group),
            cards.animate.set_color(RED_E), # Turn stack red to indicate danger/full
            run_time=4
        )
        self.wait(1)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 29.06
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
