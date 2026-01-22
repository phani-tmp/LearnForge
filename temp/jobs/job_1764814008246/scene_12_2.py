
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
        # Setup the structural elements
        sublayer_box = Rectangle(width=4, height=2.5, color=BLUE, fill_color=BLUE_E, fill_opacity=0.5)
        sublayer_text = Text("Sub-layer", font_size=24, color=WHITE).move_to(sublayer_box)
        sublayer_group = VGroup(sublayer_box, sublayer_text)
        # Define key positions
        start_pos = LEFT * 6
        split_pos = LEFT * 2.5
        merge_pos = RIGHT * 2.5
        end_pos = RIGHT * 6
        # Create the "Add" node
        add_circle = Circle(radius=0.4, color=YELLOW, fill_color=BLACK, fill_opacity=1).move_to(merge_pos)
        add_sign = Text("+", font_size=36, color=YELLOW).move_to(add_circle)
        add_node = VGroup(add_circle, add_sign)
        # Create the paths
        # Path 1: Through the layer
        path_main_in = Line(start_pos, split_pos, color=GREY)
        path_through = Line(split_pos, merge_pos, color=GREY) # Goes through box
        path_out = Line(merge_pos, end_pos, color=GREY)
        # Path 2: The Residual Highway (Arcing over)
        # We create a path that goes Up, Right, Down
        path_residual = VGroup(
            Line(split_pos, split_pos + UP * 2),
            Line(split_pos + UP * 2, merge_pos + UP * 2),
            Line(merge_pos + UP * 2, merge_pos)
        )
        # Make a smooth curve for the visual highway effect
        highway_curve = ArcBetweenPoints(split_pos, merge_pos, angle=-PI/1.5, color=YELLOW_E, stroke_width=2)
        # Create the Data Vector (represented as a geometric shape)
        data_square = Square(side_length=0.5, color=TEAL, fill_opacity=1)
        data_label = Text("x", font_size=24, color=WHITE).next_to(data_square, UP, buff=0.1)
        input_packet = VGroup(data_square, data_label).move_to(start_pos)
        # Animation Sequence starts here
        # 1. Setup Scene (2s)
        self.play(
            FadeIn(sublayer_group),
            Create(add_node),
            Create(path_main_in),
            Create(path_out),
            run_time=2
        )
        # 2. Input enters (2s)
        self.play(
            FadeIn(input_packet),
            input_packet.animate.move_to(split_pos),
            run_time=2,
            rate_func=linear
        )
        # 3. The Split (Residual Connection) (1s)
        # Create two copies: one for processing, one for the highway
        packet_process = input_packet.copy()
        packet_residual = input_packet.copy()
        # Visual trick: Transform original into a group of two
        process_group = VGroup(packet_process, packet_residual)
        self.play(
            ReplacementTransform(input_packet, process_group),
            Create(highway_curve), # Reveal the highway path
            run_time=1
        )
        # 4. Processing and Bypassing (4s)
        # Packet 1 goes through box (changes color to imply processing)
        # Packet 2 takes the highway (stays same)
        # Define target for processed packet (inside box then to merge)
        packet_process_target = packet_process.copy().set_color(BLUE_A).move_to(merge_pos)
        # Define target for residual packet (arcing over to merge)
        packet_residual_target = packet_residual.copy().move_to(merge_pos)
        self.play(
            MoveAlongPath(packet_residual, highway_curve),
            packet_process.animate.move_to(merge_pos).set_color(BLUE_B),
            run_time=4,
            rate_func=smooth
        )
        # 5. The Addition / Merge (2s)
        # Explanation: x + Sublayer(x)
        output_packet = Square(side_length=0.6, color=GREEN, fill_opacity=1).move_to(merge_pos)
        output_label = Text("Output", font_size=20).next_to(output_packet, UP)
        output_group = VGroup(output_packet, output_label)
        # Flash the add node
        self.play(
            Indicate(add_node, color=WHITE, scale_factor=1.2),
            ReplacementTransform(VGroup(packet_process, packet_residual), output_group),
            run_time=2
        )
        # 6. The "Highway" Emphasis (4s)
        # Show the flow continuing and highlight the residual path as the "safe route"
        highway_glow = highway_curve.copy().set_color(YELLOW).set_stroke(width=6, opacity=0.8)
        self.play(
            output_group.animate.move_to(end_pos),
            FadeIn(highway_glow),
            run_time=2
        )
        self.play(
            FadeOut(highway_glow),
            Wiggle(output_group),
            run_time=2
        )
        # Total estimated time: ~15-16s
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 15.164
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
