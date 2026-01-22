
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
        # 1. SETUP AXES AND FUNCTIONS
        # ---------------------------
        # Define sigmoid function for the curve
        def sigmoid(x):
            return 1 / (1 + np.exp(-x))
        # Define derivative for tangent slope
        def sigmoid_prime(x):
            s = sigmoid(x)
            return s * (1 - s)
        # Create Axes
        # Replacing GREY with WHITE to comply with color constraints
        axes = Axes(
            x_range=[-6, 6, 1],
            y_range=[0, 1, 0.5],
            x_length=6,
            y_length=3,
            axis_config={"color": WHITE},
            tips=False
        ).to_edge(LEFT, buff=1)
        # Plot the Softmax-like S-curve
        curve = axes.plot(sigmoid, color=BLUE, stroke_width=4)
        curve_label = Text("Softmax / Activation", font_size=20, color=BLUE).next_to(curve, UP)
        # 2. SETUP DYNAMIC ELEMENTS (POINTS & TANGENTS)
        # ---------------------------------------------
        # ValueTrackers for the x-position of data points
        x_tracker_1 = ValueTracker(-5)
        x_tracker_2 = ValueTracker(5)
        # Function to create a dot and tangent line based on a tracker
        def get_dot_and_tangent(tracker, color):
            x_val = tracker.get_value()
            y_val = sigmoid(x_val)
            point = axes.c2p(x_val, y_val)
            # Dot
            dot = Dot(point, color=color, radius=0.12)
            # Tangent Line
            slope = sigmoid_prime(x_val)
            # Calculate angle for visual rotation
            p1 = axes.c2p(x_val, y_val)
            p2 = axes.c2p(x_val + 0.1, y_val + slope * 0.1)
            angle = np.arctan2(p2[1] - p1[1], p2[0] - p1[0])
            # FIX: Line() does not accept 'length' argument. 
            # Defined start and end points manually to create a line of length 1.5 centered at origin.
            # LEFT is [-1,0,0], RIGHT is [1,0,0]. Distance is 2.
            # Scaling by 0.75 gives distance 1.5 (from -0.75 to 0.75).
            line = Line(LEFT * 0.75, RIGHT * 0.75, color=RED if abs(slope) < 0.05 else GREEN)
            line.rotate(angle).move_to(point)
            return VGroup(line, dot)
        # Create the dynamic objects using always_redraw
        point_group_1 = always_redraw(lambda: get_dot_and_tangent(x_tracker_1, YELLOW))
        point_group_2 = always_redraw(lambda: get_dot_and_tangent(x_tracker_2, YELLOW))
        # 3. SETUP NEURAL NETWORK VISUALIZATION
        # -------------------------------------
        # Simple NN geometry to the right
        layer_sizes = [3, 4, 2]
        layers = VGroup()
        start_x = 2.5
        for i, size in enumerate(layer_sizes):
            layer = VGroup()
            for j in range(size):
                y = (j - (size - 1) / 2) * 0.8
                node = Circle(radius=0.15, color=WHITE, stroke_width=2)
                node.move_to([start_x + i * 1.5, y, 0])
                layer.add(node)
            layers.add(layer)
        # Create connections (weights)
        edges = VGroup()
        for i in range(len(layers) - 1):
            layer_edges = VGroup()
            for n1 in layers[i]:
                for n2 in layers[i+1]:
                    # GREY replaced with WHITE for constraint compliance
                    edge = Line(n1.get_center(), n2.get_center(), stroke_width=1, color=WHITE)
                    layer_edges.add(edge)
            edges.add(layer_edges)
        nn_group = VGroup(edges, layers)
        nn_label = Text("Model Training", font_size=20, color=WHITE).next_to(nn_group, UP)
        # 4. ANIMATION SEQUENCE
        # ------------------------------------
        # Scene Start: Show Graph with points at edges
        self.play(
            Create(axes),
            Create(curve),
            Write(curve_label),
            FadeIn(point_group_1),
            FadeIn(point_group_2),
            run_time=2
        )
        # Move Points to Center (Scaling Down)
        self.play(
            x_tracker_1.animate.set_value(-0.8),
            x_tracker_2.animate.set_value(0.8),
            run_time=4,
            rate_func=smooth
        )
        # Show Neural Network appearing
        self.play(
            FadeIn(nn_group),
            Write(nn_label),
            run_time=1.5
        )
        # Animate Weights Updating (Active Learning)
        active_edges = edges.copy()
        active_edges.set_color(YELLOW)
        active_edges.set_stroke(width=3)
        self.play(
            FadeIn(active_edges, run_time=0.5),
            active_edges.animate.set_stroke(width=1).set_color(GREEN),
            run_time=2
        )
        # Final stable state
        self.play(
            FadeOut(active_edges),
            edges.animate.set_color(GREEN).set_stroke(width=2),
            run_time=1.9
        )
        self.wait(0.1)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 13.412
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
