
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
                # Scene 3: Efficient Memory Management: Multi-Head Latent Attention (MLA) for Faster Inference - Part 1
        # Setup the Neural Network Visual
        def create_neural_network(layer_sizes, node_radius=0.15, spacing=0.8):
            layers = VGroup()
            for x, size in enumerate(layer_sizes):
                layer = VGroup()
                for y in range(size):
                    node = Circle(radius=node_radius, color=BLUE, fill_opacity=0.5)
                    node.move_to(RIGHT * (x * spacing * 2) + UP * ((y - size / 2 + 0.5) * spacing * 1.5))
                    layer.add(node)
                layers.add(layer)
            edges = VGroup()
            for i in range(len(layers) - 1):
                for node_a in layers[i]:
                    for node_b in layers[i + 1]:
                        edge = Line(node_a.get_center(), node_b.get_center(), stroke_width=1, stroke_opacity=0.3, color=GREY)
                        edges.add(edge)
            return VGroup(edges, layers)
        # Main Scene Logic
        network = create_neural_network([3, 5, 5, 3])
        network.scale(0.8).to_edge(LEFT, buff=1)
        # Labels
        brain_label = MathTex(r"\text{LLM Inference}").next_to(network, DOWN)
        kv_label = MathTex(r"\text{KV Cache (Memory)}").to_edge(RIGHT, buff=1.5).shift(UP * 3)
        kv_box = Rectangle(width=2.5, height=5, color=WHITE, stroke_opacity=0.5).next_to(kv_label, DOWN, buff=0.2)
        kv_base = Line(kv_box.get_corner(DL), kv_box.get_corner(DR), color=WHITE)
        # Text Output Area
        output_text_label = MathTex(r"\text{Generated Output:}").to_edge(UP, buff=1).shift(LEFT * 2)
        output_stream = VGroup() # Will hold the words
        # Initial Animation
        self.play(
            FadeIn(network),
            Write(brain_label),
            Create(kv_label),
            Create(kv_base),
            Write(output_text_label),
            run_time=2
        )
        # Narration context: "As a model generates text..."
        # Sentence to generate
        sentence = ["The", "model", "must", "store", "keys", "and", "values", "for", "every", "single", "token", "generated."]
        kv_stack = VGroup()
        # Visual parameters
        block_height = 0.35
        block_width = 2.0
        start_color = GREEN
        end_color = RED
        # Animation Loop
        total_duration = 18.0 # Remaining time
        step_time = total_duration / len(sentence)
        for i, word in enumerate(sentence):
            # 1. Flash Network (Thinking)
            self.play(
                network.animate.set_color(YELLOW),
                run_time=0.2,
                rate_func=linear
            )
            self.play(
                network.animate.set_color(BLUE),
                run_time=0.1,
                rate_func=linear
            )
            # 2. Generate Word
            new_word = Text(word, font_size=24).next_to(output_text_label, RIGHT).shift(RIGHT * (len(output_stream) * 1.2) + DOWN * 0.1)
            # Simple wrap logic for visuals if it gets too long
            if len(output_stream) > 5:
                new_word.next_to(output_stream[0], DOWN, aligned_edge=LEFT).shift(RIGHT * ((len(output_stream)-6) * 1.2))
            output_stream.add(new_word)
            # 3. Create KV Block (The Memory)
            # Calculate color based on stack height (Memory Pressure)
            alpha = i / len(sentence)
            current_color = interpolate_color(start_color, end_color, alpha)
            kv_block = Rectangle(
                width=block_width, 
                height=block_height, 
                fill_color=current_color, 
                fill_opacity=0.8, 
                stroke_color=WHITE, 
                stroke_width=1
            )
            # Start block at network, move to stack
            kv_block.move_to(network.get_right())
            # Target position in stack
            target_pos = kv_base.get_center() + UP * (block_height * i + block_height/2 + 0.1)
            # Animate Word and Block simultaneously
            self.play(
                FadeIn(new_word, shift=UP * 0.2),
                kv_block.animate.move_to(target_pos),
                run_time=step_time * 0.7,
                rate_func=smooth
            )
            kv_stack.add(kv_block)
            # Update stack color to show pressure (turning previous blocks redder)
            if i > 2:
                self.play(
                    kv_stack.animate.set_color(current_color),
                    run_time=step_time * 0.2
                )
        # Final Emphasis on the Bottleneck
        bottleneck_label = MathTex(r"\text{Memory Bottleneck!}", color=RED).next_to(kv_stack, LEFT)
        arrow = Arrow(bottleneck_label.get_right(), kv_stack.get_left(), color=RED)
        self.play(
            Write(bottleneck_label),
            Create(arrow),
            kv_stack.animate.set_color(RED),
            run_time=1.5
        )
        self.wait(1)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 21.284
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
