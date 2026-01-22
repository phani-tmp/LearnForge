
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
try:
    from manim_chemistry import *
except ImportError:
    pass

class MyScene(MovingCameraScene):
    def construct(self):
        # NO HEADER - Handled by UI
        
        # Main Content
        # Create the central AI Hub
        hub_circle = Circle(radius=1.2, color=BLUE, fill_opacity=0.2)
        hub_core = Circle(radius=0.8, color=BLUE_E, fill_opacity=0.5)
        hub_text = Text("AI Hub", font_size=24, color=WHITE).move_to(hub_core)
        ai_hub = VGroup(hub_circle, hub_core, hub_text)
        # Define Hospital locations (simulating geographic spread)
        # Using standard directions and vector math
        positions = [
            3.5 * LEFT + 1.5 * UP,    # NW
            3.5 * RIGHT + 1.5 * UP,   # NE
            3.5 * LEFT + 1.5 * DOWN,  # SW
            3.5 * RIGHT + 1.5 * DOWN, # SE
            0 * RIGHT + 3 * UP,       # N
            0 * RIGHT + 3 * DOWN      # S
        ]
        hospitals = VGroup()
        connections = VGroup()
        data_packets = VGroup()
        # Create hospitals and connections
        for pos in positions:
            # Hospital Icon (Square with 'H')
            bldg = Square(side_length=0.8, color=TEAL, fill_opacity=0.5)
            bldg.move_to(pos)
            label = Text("H", font_size=20, color=WHITE).move_to(bldg)
            hospital_group = VGroup(bldg, label)
            hospitals.add(hospital_group)
            # Connection Line to Center
            line = Line(start=pos, end=ORIGIN, color=GREY, stroke_width=2)
            connections.add(line)
            # Data packet (for later animation)
            packet = Dot(color=YELLOW, radius=0.08)
            packet.move_to(pos)
            data_packets.add(packet)
        # Group for the network
        network_group = VGroup(connections, hospitals, ai_hub)
        # 1. SETUP SCENE (approx 3s)
        # "To overcome these limitations, future validation requires multi-center, prospective studies."
        self.play(FadeIn(ai_hub, scale=0.5), run_time=1)
        self.play(
            Create(connections, lag_ratio=0.1),
            FadeIn(hospitals, shift=IN),
            run_time=2
        )
        # 2. DATA FLOW ANIMATION (approx 4s)
        # "This would involve testing the model in real-time across various hospitals..."
        # Animate packets moving from hospitals to the hub
        packet_animations = []
        for i, packet in enumerate(data_packets):
            # Reset packet position just in case
            packet.move_to(positions[i])
            # Create a path
            path = Line(positions[i], ORIGIN)
            packet_animations.append(MoveAlongPath(packet, path, run_time=2, rate_func=linear))
        # Play the flow animation twice to emphasize continuous data
        self.play(FadeIn(data_packets), run_time=0.5)
        self.play(*packet_animations)
        # Reset and play again quickly
        for i, packet in enumerate(data_packets):
            packet.move_to(positions[i])
        self.play(*packet_animations, run_time=1.5)
        self.play(FadeOut(data_packets), run_time=0.5)
        # 3. TRANSITION TO CHECKLIST (approx 6s)
        # "...to ensure universal reliability."
        # Shift network to left
        self.play(
            network_group.animate.scale(0.7).to_edge(LEFT),
            run_time=1.5
        )
        # Create Checklist on Right
        checklist_box = Rectangle(width=0.6, height=0.6, color=WHITE)
        checklist_text = Text("Prospective Validation", font_size=32)
        checklist_group = VGroup(checklist_box, checklist_text).arrange(RIGHT, buff=0.5)
        checklist_group.to_edge(RIGHT, buff=1.5)
        # Checkmark construction
        check_p1 = checklist_box.get_corner(DL) + 0.15 * UP + 0.1 * RIGHT
        check_p2 = checklist_box.get_center() + 0.1 * DOWN
        check_p3 = checklist_box.get_corner(UR) + 0.1 * UP + 0.1 * RIGHT # Overshoot slightly
        checkmark = VGroup(
            Line(check_p1, check_p2, color=GREEN, stroke_width=8),
            Line(check_p2, check_p3, color=GREEN, stroke_width=8)
        )
        self.play(Write(checklist_group), run_time=1.5)
        self.wait(0.5)
        self.play(Create(checkmark), run_time=1)
        # Final hold
        self.wait(2)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 13.46
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
