
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("SLO 2: The Transformer Proposa", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Setup basic shapes
        # 5 Word Vectors (Circles)
        nodes = VGroup(*[
            Circle(radius=0.4, color=BLUE, fill_opacity=0.5, stroke_width=4)
            for _ in range(5)
        ])
        nodes.arrange(RIGHT, buff=1.2)
        # Text labels
        label_seq = Text("Sequential Recurrence", font_size=36, color=BLUE_B).to_edge(UP)
        label_par = Text("Global Parallelism", font_size=36, color=YELLOW).to_edge(UP)
        label_mat = Text("Attention Matrix", font_size=36, color=TEAL).to_edge(UP)
        # SECTION 1: Recurrence (The Slow Path) (~5.5 seconds)
        self.add(nodes)
        self.play(Write(label_seq), run_time=1.0)
        # Create sequential arrows
        arrows = VGroup()
        for i in range(4):
            arrow = Arrow(
                start=nodes[i].get_right(),
                end=nodes[i+1].get_left(),
                buff=0.1,
                color=BLUE_E,
                max_tip_length_to_length_ratio=0.15
            )
            arrows.add(arrow)
        # Animate sequential lighting
        for i in range(4):
            # Light up node
            self.play(
                nodes[i].animate.set_fill(BLUE_A, opacity=1.0),
                run_time=0.3
            )
            # Draw arrow to next
            self.play(
                Create(arrows[i]),
                run_time=0.4
            )
            # Dim previous node slightly
            self.play(
                nodes[i].animate.set_fill(BLUE, opacity=0.5),
                run_time=0.2
            )
        # Light up final node
        self.play(nodes[4].animate.set_fill(BLUE_A, opacity=1.0), run_time=0.3)
        self.play(nodes[4].animate.set_fill(BLUE, opacity=0.5), run_time=0.2)
        self.wait(0.5)
        # SECTION 2: The Proposal (Break and Flash) (~2.5 seconds)
        # Break the recurrence
        self.play(
            FadeOut(arrows),
            ReplacementTransform(label_seq, label_par),
            nodes.animate.arrange(RIGHT, buff=1.5).set_color(TEAL),
            run_time=1.5
        )
        # Flash/Pulse to indicate readiness for parallel processing
        self.play(
            nodes.animate.set_fill(TEAL_A, opacity=0.8).scale(1.1),
            run_time=0.5
        )
        self.play(
            nodes.animate.set_fill(TEAL, opacity=0.5).scale(1/1.1),
            run_time=0.5
        )
        # SECTION 3: Global Dependencies (The Web) (~4 seconds)
        # Create all-to-all connections
        connections = VGroup()
        connection_map = [] # To track which line corresponds to which pair
        for i in range(5):
            for j in range(5):
                # Create a line for every pair
                start_node = nodes[i]
                end_node = nodes[j]
                # Curve slightly to see bidirectional flow, straight if self
                if i == j:
                    # Self loop representation (small circle on top)
                    line = Circle(radius=0.15, color=YELLOW, stroke_width=1).next_to(nodes[i], UP, buff=0)
                else:
                    line = Line(
                        start_node.get_center(), 
                        end_node.get_center(), 
                        stroke_width=1.5, 
                        color=YELLOW
                    )
                line.set_opacity(0.0) # Start invisible
                connections.add(line)
                connection_map.append((i, j, line))
        # Explosion of connections (Parallelism)
        self.play(
            connections.animate.set_opacity(0.6),
            run_time=2.0,
            rate_func=linear
        )
        # Pulse the connections to show information flow
        self.play(
            connections.animate.set_stroke(width=3, opacity=1.0).set_color(YELLOW_A),
            run_time=0.8
        )
        self.play(
            connections.animate.set_stroke(width=1.5, opacity=0.6).set_color(YELLOW),
            run_time=0.8
        )
        # SECTION 4: The Heatmap Grid (Matrix Morph) (~5.8 seconds)
        self.play(ReplacementTransform(label_par, label_mat), run_time=1.0)
        # Define the grid
        grid_squares = VGroup()
        grid_side = 0.6
        grid_buff = 0.05
        # We need to map the lines to the squares
        transforms = []
        for idx, (i, j, line) in enumerate(connection_map):
            # Create the target square
            sq = Square(side_length=grid_side, fill_opacity=1, stroke_width=1, stroke_color=WHITE)
            # Calculate opacity based on "attention"
            # Diagonal (self-attention) is bright
            if i == j:
                sq.set_fill(YELLOW, opacity=1.0)
            # Neighbors are somewhat bright
            elif abs(i - j) == 1:
                sq.set_fill(YELLOW, opacity=0.6)
            # Far away is dim
            else:
                sq.set_fill(PURPLE, opacity=0.2)
            grid_squares.add(sq)
            # Position in a 5x5 grid
            # Centered on screen
            x_pos = (j - 2) * (grid_side + grid_buff)
            y_pos = (2 - i) * (grid_side + grid_buff) # Top row is index 0
            sq.move_to([x_pos, y_pos, 0])
            # Prepare transform
            transforms.append(ReplacementTransform(line, sq))
        # Move nodes to act as axis labels
        x_axis_nodes = nodes.copy()
        y_axis_nodes = nodes.copy()
        # Animation: Morph lines into grid squares
        # Also fade out original nodes and move copies to axes
        self.play(
            *transforms,
            FadeOut(nodes),
            run_time=2.5,
            rate_func=smooth
        )
        # Add axis labels (Text numbers)
        axis_labels = VGroup()
        for i in range(5):
            # Top labels (Col j)
            t = Text(str(i+1), font_size=24, color=TEAL).next_to(grid_squares[i], UP)
            # Left labels (Row i)
            l = Text(str(i+1), font_size=24, color=TEAL).next_to(grid_squares[i*5], LEFT)
            axis_labels.add(t, l)
        self.play(Write(axis_labels), run_time=1.0)
        # Final highlight of the diagonal (Self-Attention)
        diagonal = VGroup(*[grid_squares[i*5 + i] for i in range(5)])
        self.play(
            diagonal.animate.set_stroke(color=WHITE, width=4),
            run_time=1.0
        )
        self.wait(1.0)
        
        # Dynamic Duration Hold
        # We wait for the specific audio duration passed by the engine
        self.wait(17.824)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
