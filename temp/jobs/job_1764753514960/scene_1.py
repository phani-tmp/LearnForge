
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
        header = Text("SLO 1: The Bottleneck of Recur", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Create the Nodes (Hidden States)
        nodes = VGroup()
        node_labels = VGroup()
        inputs = VGroup()
        input_arrows = VGroup()
        recur_arrows = VGroup()
        # Geometry Setup
        for i in range(5):
            # Hidden State Node
            node = Circle(radius=0.5, color=GREY, fill_opacity=0.3, stroke_width=4)
            label = Text(f"h{i+1}", font_size=24).move_to(node.get_center())
            # Input Vector (3x1 stack of squares)
            vec = VGroup(*[Square(side_length=0.2, color=TEAL, fill_opacity=0.8) for _ in range(3)])
            vec.arrange(DOWN, buff=0.05)
            vec.next_to(node, DOWN, buff=1.5)
            # Input Arrow (x -> h)
            in_arrow = Arrow(start=vec.get_top(), end=node.get_bottom(), buff=0.1, color=TEAL)
            nodes.add(node)
            node_labels.add(label)
            inputs.add(vec)
            input_arrows.add(in_arrow)
        nodes.arrange(RIGHT, buff=1.5)
        # Re-align inputs and labels after arranging nodes
        for i, node in enumerate(nodes):
            node_labels[i].move_to(node)
            inputs[i].next_to(node, DOWN, buff=1.5)
            input_arrows[i].put_start_and_end_on(inputs[i].get_top() + UP*0.1, node.get_bottom() - UP*0.1)
            # Recurrent Arrow (h_t-1 -> h_t)
            if i > 0:
                r_arrow = Arrow(start=nodes[i-1].get_right(), end=node.get_left(), buff=0.1, color=GREY)
                recur_arrows.add(r_arrow)
        # Grouping for scene management
        full_network = VGroup(inputs, input_arrows, nodes, node_labels, recur_arrows)
        full_network.move_to(ORIGIN)
        # Create Weights Matrix (Visual representation only)
        weights_matrix = VGroup(*[Square(side_length=0.1, color=YELLOW, fill_opacity=1) for _ in range(9)])
        weights_matrix.arrange_in_grid(3, 3, buff=0.05)
        # Create "Padlock" geometry
        def get_lock():
            body = Square(side_length=0.4, color=RED, fill_opacity=0.8)
            shackle = Arc(radius=0.2, start_angle=0, angle=PI, color=RED, stroke_width=4)
            shackle.next_to(body, UP, buff=-0.1)
            lock = VGroup(shackle, body)
            return lock
        locks = VGroup(*[get_lock().move_to(nodes[i].get_top() + UP*0.4) for i in range(5)])
        # 1. SETUP (2s)
        self.play(
            FadeIn(nodes, shift=UP),
            FadeIn(node_labels, shift=UP),
            FadeIn(inputs, shift=UP),
            Create(input_arrows),
            Create(recur_arrows),
            run_time=2
        )
        # 2. SEQUENTIAL PROCESSING (4s)
        # Pulse travels h1 -> h5
        for i in range(5):
            # Highlight input processing
            self.play(
                inputs[i].animate.set_color(YELLOW),
                input_arrows[i].animate.set_color(YELLOW),
                run_time=0.2
            )
            # Show Matrix Flash (computation)
            weights_matrix.move_to(nodes[i].get_center())
            self.add(weights_matrix)
            # If not first node, show recurrent pulse
            if i > 0:
                pulse = Line(recur_arrows[i-1].get_start(), recur_arrows[i-1].get_end(), color=YELLOW, stroke_width=6)
                self.play(
                    ShowPassingFlash(pulse, time_width=0.5),
                    run_time=0.4
                )
            # Activation
            self.remove(weights_matrix)
            self.play(
                nodes[i].animate.set_color(BLUE).set_fill(opacity=0.6),
                node_labels[i].animate.set_color(WHITE),
                run_time=0.2
            )
        # 3. RESET & PARALLEL ATTEMPT (3s)
        # Reset nodes to grey
        self.play(
            nodes.animate.set_color(GREY).set_fill(opacity=0.3),
            inputs.animate.set_color(TEAL),
            input_arrows.animate.set_color(TEAL),
            run_time=1
        )
        # Parallelize Text
        parallel_text = Text("PARALLELIZE?", font_size=36, color=RED).next_to(nodes, UP, buff=1)
        self.play(Write(parallel_text), run_time=1)
        # Try to activate all at once - FAILURE
        self.play(
            nodes[0].animate.set_color(BLUE).set_fill(opacity=0.6), # h1 succeeds
            FadeIn(locks[1:], scale=0.5), # h2-h5 lock
            run_time=1
        )
        # 4. THE BOTTLENECK RESOLUTION (7.3s)
        # Pulse must travel to break locks
        for i in range(1, 5):
            # Pulse moves from prev node
            pulse = Line(recur_arrows[i-1].get_start(), recur_arrows[i-1].get_end(), color=YELLOW, stroke_width=8)
            self.play(
                ShowPassingFlash(pulse, time_width=0.3),
                run_time=0.8
            )
            # Lock shatters and node activates
            self.play(
                locks[i].animate.scale(1.5).set_opacity(0), # Shatter effect
                nodes[i].animate.set_color(BLUE).set_fill(opacity=0.6),
                run_time=0.4
            )
        self.play(FadeOut(parallel_text), FadeOut(locks), run_time=1)
        self.wait(0.5)
        
        # Dynamic Duration Hold
        # We wait for the specific audio duration passed by the engine
        self.wait(16.288)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
