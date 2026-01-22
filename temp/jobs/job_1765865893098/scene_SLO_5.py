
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

class MyScene(MovingCameraScene):
    def construct(self):
        # NO HEADER - Handled by UI
        
        # Main Content
        # Create the Neural Network Visualization (Left Side)
        # We build a simple Multi-Layer Perceptron manually using geometric shapes
        layers_config = [3, 5, 5, 2]  # Neurons per layer
        neuron_radius = 0.15
        layer_spacing = 1.2
        neuron_spacing = 0.6
        neurons = VGroup()
        edges = VGroup()
        # Create Neurons
        for i, num_neurons in enumerate(layers_config):
            layer_neurons = VGroup()
            for j in range(num_neurons):
                neuron = Circle(radius=neuron_radius, color=BLUE, fill_opacity=0.5)
                # Center the layer vertically
                y_pos = (j - (num_neurons - 1) / 2) * neuron_spacing
                x_pos = (i - (len(layers_config) - 1) / 2) * layer_spacing
                neuron.move_to(RIGHT * x_pos + UP * y_pos)
                layer_neurons.add(neuron)
            neurons.add(layer_neurons)
        # Create Edges (Full connectivity initially)
        edges_to_remove = VGroup()
        edges_to_keep = VGroup()
        for i in range(len(layers_config) - 1):
            curr_layer = neurons[i]
            next_layer = neurons[i + 1]
            edge_index = 0
            for n1 in curr_layer:
                for n2 in next_layer:
                    edge = Line(n1.get_center(), n2.get_center(), stroke_width=1, color=GREY)
                    edges.add(edge)
                    # Mark random edges for "pruning" (every other edge for visual simplicity)
                    if edge_index % 2 != 0:
                        edges_to_remove.add(edge)
                    else:
                        edges_to_keep.add(edge)
                    edge_index += 1
        # Group the whole network and position it
        nn_group = VGroup(edges, neurons).scale(0.8).to_edge(LEFT, buff=1.0)
        # Create the Loss Graph (Right Side)
        # Axes
        axes_origin = RIGHT * 2 + DOWN * 1.5
        x_axis = Arrow(start=axes_origin, end=axes_origin + RIGHT * 4, color=WHITE, buff=0)
        y_axis = Arrow(start=axes_origin, end=axes_origin + UP * 3.5, color=WHITE, buff=0)
        x_label = Text("Steps", font_size=18).next_to(x_axis, DOWN)
        y_label = Text("Loss", font_size=18).next_to(y_axis, LEFT)
        graph_group = VGroup(x_axis, y_axis, x_label, y_label)
        # Loss Curve Parts
        # Part 1: Initial training (High to Low)
        p1 = axes_origin + UP * 3          # Start high
        p2 = axes_origin + RIGHT * 1 + UP * 0.5 # Drop quickly
        p3 = axes_origin + RIGHT * 2 + UP * 0.4 # Stabilize
        curve_start = VMobject().set_color(RED)
        curve_start.set_points_smoothly([p1, p1 + RIGHT*0.2, p2, p3])
        # Part 2: Post-compression (Stays flat)
        p4 = axes_origin + RIGHT * 3.8 + UP * 0.35
        curve_end = VMobject().set_color(GREEN)
        curve_end.set_points_smoothly([p3, p4])
        # Text Labels
        tech_text = Text("Technique: Pruning", font_size=24, color=YELLOW).next_to(nn_group, UP)
        stable_text = Text("Loss Stable", font_size=24, color=GREEN).next_to(curve_end, UP, buff=0.1)
        # ANIMATION SEQUENCE (Total approx 12.5s)
        # 1. Setup (2s)
        self.play(
            Create(neurons),
            Create(edges),
            Create(graph_group),
            run_time=2
        )
        # 2. Initial Training (2s)
        # Show loss dropping
        self.play(
            Create(curve_start),
            neurons.animate.set_color(BLUE_E), # darken slightly to show "trained"
            run_time=2
        )
        # 3. Introduce Efficiency Concept (1s)
        self.play(Write(tech_text), run_time=1)
        # 4. Apply Compression (Pruning + Shrinking) (3.5s)
        # "Pruning" means removing edges. "Quantization" implied by shrinking/simplifying.
        # We fade out specific edges and shrink the whole model.
        self.play(
            FadeOut(edges_to_remove),
            edges_to_keep.animate.set_color(GREEN), # Change color to show optimization
            neurons.animate.set_color(GREEN).scale(0.7), # Shrink nodes
            nn_group.animate.scale(0.7), # Shrink overall structure
            run_time=3.5
        )
        # 5. Show Stability (2s)
        # Draw the flat part of the curve showing it doesn't spike
        self.play(
            Create(curve_end),
            Write(stable_text),
            run_time=2
        )
        # 6. Final Hold (1.5s)
        # Emphasize the result
        final_rect = Rectangle(width=4.5, height=2.5, color=GREEN).move_to(nn_group.get_center())
        self.play(
            Create(final_rect),
            FadeOut(final_rect), # Pulse effect
            run_time=1.5
        )
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 12.428
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
