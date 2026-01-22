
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
        # Create the chain of nodes representing the RNN sequence
        num_nodes = 9
        nodes = VGroup()
        for i in range(num_nodes):
            node = Circle(radius=0.35, color=BLUE, fill_opacity=0.2, stroke_width=3)
            nodes.add(node)
        nodes.arrange(RIGHT, buff=0.6)
        nodes.move_to(ORIGIN)
        # Create arrows connecting the nodes to imply sequence direction
        arrows = VGroup()
        for i in range(num_nodes - 1):
            start = nodes[i].get_right()
            end = nodes[i+1].get_left()
            arrow = Arrow(start, end, buff=0.05, color=GREY, max_tip_length_to_length_ratio=0.2, stroke_width=2)
            arrows.add(arrow)
        # Labels for context
        start_text = Text("Start", font_size=24, color=WHITE).next_to(nodes[0], UP)
        end_text = Text("End", font_size=24, color=WHITE).next_to(nodes[-1], UP)
        context_text = Text("Long Sequence Dependency", font_size=32, color=TEAL).to_edge(UP)
        # The information packet (starts bright and large)
        packet = Dot(radius=0.2, color=YELLOW)
        packet.move_to(nodes[0].get_center())
        packet_glow = Circle(radius=0.3, color=YELLOW, fill_opacity=0.4, stroke_width=0).move_to(packet)
        packet_group = VGroup(packet_glow, packet)
        # ANIMATION SEQUENCE (Total ~12s)
        # 1. Setup the scene (2s)
        self.play(
            FadeIn(nodes, lag_ratio=0.1),
            Create(arrows, lag_ratio=0.1),
            Write(context_text),
            run_time=2.0
        )
        # 2. Introduce start/end and the packet (1.5s)
        self.play(
            FadeIn(start_text),
            FadeIn(end_text),
            FadeIn(packet_group),
            run_time=1.5
        )
        # 3. The Journey: Packet moves and fades (8s)
        # Logic: We iterate through the nodes. With each step, the packet gets smaller and dimmer.
        # Total hops = num_nodes - 1 = 8.
        # Time per hop = 8s / 8 = 1.0s.
        step_time = 1.0
        for i in range(num_nodes - 1):
            target_node = nodes[i+1]
            # Calculate degradation
            # Opacity goes from 1.0 down to 0.1
            # Scale goes down by a factor each time
            self.play(
                packet_group.animate.move_to(target_node.get_center()),
                packet_group.animate.scale(0.85), # Shrinks by 15% each step
                packet_group.animate.set_opacity(1.0 - ((i + 1) * 0.1)), # Reduces opacity linearly
                run_time=step_time,
                rate_func=linear
            )
            # Flash the current node briefly to show "processing" but failing to retain full info
            if i < num_nodes - 2:
                self.play(
                    nodes[i+1].animate.set_stroke(color=TEAL, width=5),
                    run_time=0.1
                )
                self.play(
                    nodes[i+1].animate.set_stroke(color=BLUE, width=3),
                    run_time=0.1
                )
        # 4. Final realization (0.5s)
        # Show the packet is barely visible at the end
        final_label = Text("Information Lost", font_size=20, color=RED).next_to(packet_group, DOWN)
        self.play(FadeIn(final_label), run_time=0.52)
        
        # Dynamic Duration Hold
        # We wait for the specific audio duration passed by the engine
        self.wait(12.02)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
