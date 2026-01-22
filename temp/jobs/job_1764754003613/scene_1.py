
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
        # Header setup
        header = Text("SLO 1: The Limitations of Recu", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Setup main groups
        rnn_group = VGroup()
        nodes = VGroup()
        arrows = VGroup()
        input_vectors = VGroup()
        input_arrows = VGroup()
        # Create 5 Hidden State Nodes
        for i in range(5):
            node = Circle(radius=0.4, color=BLUE, fill_opacity=0.5, stroke_width=4)
            nodes.add(node)
        nodes.arrange(RIGHT, buff=1.5)
        nodes.shift(LEFT * 1 + UP * 0.5) # Center slightly left and up
        # Create Horizontal Connections (Arrows)
        for i in range(4):
            arrow = Arrow(
                start=nodes[i].get_right(), 
                end=nodes[i+1].get_left(), 
                buff=0.1, 
                color=BLUE_E, 
                max_tip_length_to_length_ratio=0.15
            )
            arrows.add(arrow)
        # Create Inputs (4x1 Vectors) and Input Arrows
        for node in nodes:
            # 4 small rectangles representing vector components
            vector_box = VGroup(*[
                Rectangle(height=0.15, width=0.4, color=TEAL, fill_opacity=0.8, stroke_width=1) 
                for _ in range(4)
            ])
            vector_box.arrange(DOWN, buff=0.05)
            vector_box.next_to(node, DOWN, buff=0.8)
            # Arrow from vector to node
            in_arrow = Arrow(
                start=vector_box.get_top(), 
                end=node.get_bottom(), 
                buff=0.1, 
                color=TEAL_E,
                max_tip_length_to_length_ratio=0.2
            )
            input_vectors.add(vector_box)
            input_arrows.add(in_arrow)
        rnn_group.add(nodes, arrows, input_vectors, input_arrows)
        # Create GPU Grid (16 cores)
        gpu_cores = VGroup(*[
            Square(side_length=0.4, color=GRAY, fill_opacity=0.2, stroke_width=2) 
            for _ in range(16)
        ])
        gpu_cores.arrange_in_grid(rows=4, cols=4, buff=0.1)
        gpu_cores.to_corner(UR, buff=1.0)
        gpu_label = Text("GPU Cores", font_size=24, color=GRAY).next_to(gpu_cores, UP, buff=0.2)
        # Titles
        title = Text("Sequential Processing", font_size=36).to_corner(UL)
        subtitle = Text("Wait for previous state...", font_size=24, color=YELLOW).next_to(title, DOWN)
        # --- ANIMATION START (Total ~20.5s) ---
        # 1. Setup Scene (2.0s)
        self.play(
            LaggedStart(
                Create(nodes), 
                Create(input_vectors),
                run_time=1.0
            ),
            FadeIn(gpu_cores),
            Write(gpu_label),
            Write(title)
        )
        self.play(
            Create(arrows), 
            Create(input_arrows),
            run_time=1.0
        )
        # 2. Visualize Sequential Bottleneck (7.5s)
        # Pulse travels node by node, waiting for the previous one.
        # Only ONE GPU core lights up to show lack of parallelization.
        for i in range(5):
            # Determine which GPU core lights up (always the same one or sequential to show serial usage)
            # Using index 0 to emphasize single-threaded nature effectively
            active_core = gpu_cores[0] 
            # Animate Input feeding in
            self.play(
                input_vectors[i].animate.set_color(YELLOW),
                Indicate(input_arrows[i], color=YELLOW, scale_factor=1.2),
                active_core.animate.set_fill(YELLOW, opacity=1.0), # GPU core active
                run_time=0.5
            )
            # Process Node
            self.play(
                nodes[i].animate.set_fill(YELLOW, opacity=0.8),
                run_time=0.5
            )
            # Pass to next (if not last)
            if i < 4:
                self.play(
                    ShowPassingFlash(arrows[i].copy().set_color(YELLOW), time_width=0.5),
                    active_core.animate.set_fill(GRAY, opacity=0.2), # GPU core idle
                    input_vectors[i].animate.set_color(TEAL),
                    nodes[i].animate.set_fill(BLUE, opacity=0.5),
                    run_time=0.5
                )
            else:
                # Reset last node and core
                self.play(
                    active_core.animate.set_fill(GRAY, opacity=0.2),
                    input_vectors[i].animate.set_color(TEAL),
                    nodes[i].animate.set_fill(BLUE, opacity=0.5),
                    run_time=0.5
                )
        # 3. Visualize Vanishing Gradient / Information Loss (6.0s)
        # Change title
        new_title = Text("Information Loss (Vanishing Gradient)", font_size=36).to_corner(UL)
        self.play(
            Transform(title, new_title),
            FadeOut(subtitle),
            run_time=1.0
        )
        # Create a pulse object
        pulse_tracker = ValueTracker(nodes[0].get_x())
        pulse_dot = Dot(radius=0.15, color=YELLOW).move_to(nodes[0].get_center())
        # Logic to fade color as it moves right
        # Start X: nodes[0], End X: nodes[4]
        start_x = nodes[0].get_x()
        end_x = nodes[4].get_x()
        total_dist = end_x - start_x
        def update_pulse(mob):
            current_x = pulse_tracker.get_value()
            # Move horizontally, keep Y fixed
            mob.move_to([current_x, nodes[0].get_y(), 0])
            # Calculate progress 0.0 to 1.0
            alpha = (current_x - start_x) / total_dist
            # Interpolate color: Yellow -> Transparent Gray
            # We use set_color for the core color and set_opacity for fading
            new_color = interpolate_color(YELLOW, GREY, alpha)
            mob.set_color(new_color)
            mob.set_opacity(1.0 - alpha * 0.9) # Fade to nearly transparent
        pulse_dot.add_updater(update_pulse)
        self.add(pulse_dot)
        self.play(
            pulse_tracker.animate.set_value(end_x),
            run_time=5.0,
            rate_func=linear
        )
        pulse_dot.remove_updater(update_pulse)
        # 4. Conclusion / Hold (5.0s)
        # Show the last node dim and the first node bright to contrast
        rect_long_term = Rectangle(height=1.2, width=1.2, color=RED).move_to(nodes[4])
        text_forgot = Text("?", color=RED, font_size=48).move_to(nodes[4])
        self.play(
            FadeOut(pulse_dot),
            Create(rect_long_term),
            Write(text_forgot),
            nodes[0].animate.set_fill(YELLOW, opacity=0.8), # Highlight start
            run_time=2.0
        )
        # Final zoom out slightly to see the whole system failure
        self.play(
            self.camera.frame.animate.scale(1.1),
            run_time=3.0
        )
        
        # Dynamic Duration Hold
        # We wait for the specific audio duration passed by the engine
        self.wait(20.464)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
