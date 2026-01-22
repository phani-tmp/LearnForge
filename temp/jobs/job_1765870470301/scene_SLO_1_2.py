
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
        # SLO 1: The 'Career GPS' Framework - Part 2
        # Visualizing the transformation from Job Title to Learning Roadmap
        # 1. Setup: Define the main title
        target_title = Text("Full Stack Developer", font_size=48, weight=BOLD, color=BLUE)
        target_title.move_to(ORIGIN)
        # 2. Setup: Define the exploded skills nodes
        skill_names = ["Python", "React", "SQL", "System Design", "DevOps", "Algorithms"]
        skill_nodes = VGroup()
        # Create nodes in a circular pattern initially
        radius = 3.0
        for i, skill in enumerate(skill_names):
            angle = i * (2 * PI / len(skill_names))
            x = radius * np.cos(angle)
            y = radius * np.sin(angle)
            # Node visual: Circle with text
            circle = Circle(radius=0.7, color=TEAL, fill_opacity=0.2, stroke_width=2)
            text = Text(skill, font_size=18, color=WHITE)
            node = VGroup(circle, text)
            node.move_to([x, y, 0])
            skill_nodes.add(node)
        # 3. Setup: Define Bridge Endpoints (Point A and Point B)
        # Point A: "Current State" (Bottom Left)
        start_point = Dot(point=DL * 3 + RIGHT * 1, radius=0.2, color=GREY)
        start_label = Text("You", font_size=24, color=GREY).next_to(start_point, DOWN)
        start_group = VGroup(start_point, start_label)
        # Point B: "Target Job" (Top Right)
        end_point = Dot(point=UR * 3 + LEFT * 1, radius=0.2, color=BLUE)
        end_label = Text("Goal", font_size=24, color=BLUE).next_to(end_point, UP)
        end_group = VGroup(end_point, end_label)
        # 4. Animation Sequence
        # Phase 1: The Explosion (0s - 3s)
        # Narration: "Our AI engine takes that title and reverse-engineers the perfect curriculum."
        self.play(Write(target_title), run_time=1.0)
        self.wait(0.5)
        self.play(
            ReplacementTransform(target_title, skill_nodes),
            run_time=1.5
        )
        # Phase 2: Scanning / Processing (3s - 5s)
        # Narration: "It scans thousands of market requirements..."
        # Visual: Nodes pulse and scan lines appear
        scan_lines = VGroup()
        for node in skill_nodes:
            # Create a small scanning ring around each node
            scan_ring = Circle(radius=0.8, color=YELLOW, stroke_width=1)
            scan_ring.move_to(node.get_center())
            scan_lines.add(scan_ring)
        self.play(
            Create(scan_lines),
            skill_nodes.animate.set_color(YELLOW),
            run_time=1.0
        )
        self.play(
            FadeOut(scan_lines),
            skill_nodes.animate.set_color(TEAL),
            run_time=1.0
        )
        # Phase 3: Building the Bridge (5s - 9s)
        # Narration: "...to build the exact bridge between where you are and where you need to go."
        # Show endpoints
        self.play(FadeIn(start_group), FadeIn(end_group), run_time=1.0)
        # Calculate linear positions between start and end
        bridge_vector = end_point.get_center() - start_point.get_center()
        segment_length = bridge_vector / (len(skill_nodes) + 1)
        animations = []
        bridge_connections = VGroup()
        # Move nodes to form the bridge
        for i, node in enumerate(skill_nodes):
            target_pos = start_point.get_center() + segment_length * (i + 1)
            animations.append(node.animate.move_to(target_pos).scale(0.7))
            # Create connection lines (segments of the bridge)
            if i == 0:
                # Connect Start to first node
                line = Line(start_point.get_center(), target_pos, color=BLUE_E)
                bridge_connections.add(line)
            else:
                # Connect previous node to current node
                prev_pos = start_point.get_center() + segment_length * i
                line = Line(prev_pos, target_pos, color=BLUE_E)
                bridge_connections.add(line)
            if i == len(skill_nodes) - 1:
                # Connect last node to End
                line = Line(target_pos, end_point.get_center(), color=BLUE_E)
                bridge_connections.add(line)
        # Execute alignment and bridge drawing simultaneously
        self.play(
            AnimationGroup(*animations),
            Create(bridge_connections),
            run_time=3.0
        )
        # Phase 4: Data Streams (9s - 11.66s)
        # Visual: Fast packets moving along the bridge
        packets = VGroup()
        for _ in range(5):
            packet = Dot(radius=0.08, color=YELLOW)
            packet.move_to(start_point.get_center())
            packets.add(packet)
        # Stream animation: Packets travel from Start to End
        self.play(
            LaggedStart(
                *[
                    MoveAlongPath(
                        p, 
                        Line(start_point.get_center(), end_point.get_center()), 
                        rate_func=linear
                    ) 
                    for p in packets
                ],
                lag_ratio=0.2
            ),
            run_time=2.66
        )
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 11.66
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
