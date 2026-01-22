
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
        # Create the numerical matrix data (Pre-processed One-Hot Encoded Data)
        # Columns: [Age, Gender_M, Gender_F, Smoker, Risk_Score]
        data_values = [
            ["45", "1", "0", "1", "0.8"],
            ["32", "0", "1", "0", "0.2"],
            ["60", "1", "0", "1", "0.9"],
            ["28", "0", "1", "0", "0.1"],
        ]
        # 1. Build the Spreadsheet Visual
        matrix_group = VGroup()
        for row in data_values:
            row_group = VGroup()
            for val in row:
                # Using Text instead of Text
                t = Text(val, font_size=24, color=BLUE_B)
                row_group.add(t)
            row_group.arrange(RIGHT, buff=0.8)
            matrix_group.add(row_group)
        matrix_group.arrange(DOWN, buff=0.5)
        matrix_group.move_to(ORIGIN)
        # Create a frame for the spreadsheet
        frame = Rectangle(
            width=matrix_group.width + 1,
            height=matrix_group.height + 1,
            color=BLUE_A,
            stroke_width=2
        )
        spreadsheet = VGroup(frame, matrix_group)
        # 2. Build the Network Visual (Random Forest Representation)
        # Structure: 5 Input Nodes -> 3 Decision Tree Nodes (Hidden) -> 1 Output Node
        network_group = VGroup()
        # Input Layer (Left)
        input_nodes = VGroup(*[Circle(radius=0.15, color=TEAL, fill_opacity=0.6) for _ in range(5)])
        input_nodes.arrange(DOWN, buff=0.4)
        # Hidden Layer (Middle - Squares representing Decision Trees)
        hidden_nodes = VGroup(*[Square(side_length=0.4, color=GREEN, fill_opacity=0.6) for _ in range(3)])
        hidden_nodes.arrange(DOWN, buff=0.8)
        # Output Layer (Right)
        output_node = Circle(radius=0.3, color=YELLOW, fill_opacity=0.8)
        # Group and Position
        nodes = VGroup(input_nodes, hidden_nodes, output_node)
        # Arrange layers horizontally
        input_nodes.move_to(LEFT * 1.5)
        hidden_nodes.move_to(RIGHT * 1.0)
        output_node.move_to(RIGHT * 3.5)
        # Create Connections (Edges)
        edges = VGroup()
        # Inputs to Hidden
        for i_node in input_nodes:
            for h_node in hidden_nodes:
                line = Line(i_node.get_right(), h_node.get_left(), stroke_width=1, color=GREY_B)
                edges.add(line)
        # Hidden to Output
        for h_node in hidden_nodes:
            line = Line(h_node.get_right(), output_node.get_left(), stroke_width=2, color=GREY_B)
            edges.add(line)
        network_full = VGroup(edges, nodes)
        network_full.move_to(RIGHT * 2.5) # Shift network to the right side of screen
        # 3. Animation Sequence
        # Scene Start: Show the Numerical Matrix
        # Narration: "With all categorical data now converted into a structured numerical matrix..."
        self.play(FadeIn(spreadsheet), run_time=1.5)
        # Move Spreadsheet to the Left to make room
        # Narration: "...the dataset is fully compatible."
        self.play(
            spreadsheet.animate.scale(0.8).to_edge(LEFT, buff=1.0),
            run_time=1.5
        )
        # Reveal the Network
        # Narration: "The Random Forest Classifier can now process these vectors..."
        self.play(
            Create(edges, lag_ratio=0.1),
            FadeIn(nodes),
            run_time=2.0
        )
        # 4. Data Flow Animation
        # Extract one row from the matrix to simulate a "vector" entering the model
        row_vector = matrix_group[0].copy() # Copy the first row (Age, 1, 0, 1, 0.8)
        row_vector.set_color(YELLOW)
        # Transform the numbers into "Data Packets" (Dots)
        packets = VGroup(*[Dot(radius=0.1, color=YELLOW) for _ in range(5)])
        # Align packets initially with the row vector
        for p, n in zip(packets, row_vector):
            p.move_to(n.get_center())
        self.play(
            Transform(row_vector, packets),
            run_time=0.5
        )
        # Move packets to the Input Nodes
        packet_anims = []
        for packet, node in zip(packets, input_nodes):
            packet_anims.append(packet.animate.move_to(node.get_center()))
        self.play(*packet_anims, run_time=1.2)
        # Absorb packets into nodes
        self.play(
            FadeOut(packets),
            input_nodes.animate.set_color(YELLOW).set_fill(opacity=1),
            run_time=0.5
        )
        # 5. Internal Processing (The Pulse)
        # Narration: "...to predict postoperative risks effectively."
        # Signals traveling from Input to Hidden
        signals_1 = VGroup()
        anims_1 = []
        for start_node in input_nodes:
            for end_node in hidden_nodes:
                # Create a tiny pulse
                pulse = Dot(radius=0.05, color=TEAL_A)
                pulse.move_to(start_node.get_center())
                signals_1.add(pulse)
                anims_1.append(MoveAlongPath(pulse, Line(start_node.get_center(), end_node.get_center()), rate_func=linear))
        self.play(*anims_1, run_time=1.0)
        self.remove(signals_1)
        # Hidden Nodes "Process" (Scale up/down)
        self.play(
            hidden_nodes.animate.scale(1.2).set_color(GREEN_A),
            run_time=0.3
        )
        self.play(
            hidden_nodes.animate.scale(1/1.2).set_color(GREEN),
            run_time=0.3
        )
        # Signals traveling from Hidden to Output
        signals_2 = VGroup()
        anims_2 = []
        for start_node in hidden_nodes:
            pulse = Dot(radius=0.08, color=GREEN_B)
            pulse.move_to(start_node.get_center())
            signals_2.add(pulse)
            anims_2.append(MoveAlongPath(pulse, Line(start_node.get_center(), output_node.get_center()), rate_func=linear))
        self.play(*anims_2, run_time=1.0)
        self.remove(signals_2)
        # 6. Final Output
        # Output node glows
        glow = Circle(radius=0.5, color=RED, stroke_width=0, fill_opacity=0.4).move_to(output_node)
        self.play(
            output_node.animate.set_color(RED),
            FadeIn(glow),
            run_time=0.5
        )
        # Badge Appearance
        badge_rect = RoundedRectangle(corner_radius=0.2, width=5.5, height=1.0, color=WHITE, fill_color=BLACK, fill_opacity=0.9)
        badge_text = Text("Model Training Initiated", font_size=28, color=GREEN_A)
        badge = VGroup(badge_rect, badge_text)
        badge.next_to(nodes, DOWN, buff=0.8)
        self.play(
            Write(badge),
            glow.animate.scale(1.2).set_opacity(0),
            run_time=1.5
        )
        # Final hold to match duration
        self.wait(2.0)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 14.18
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
