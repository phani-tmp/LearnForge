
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

class MyScene(ThreeDScene):
    def construct(self):
        # NO HEADER - Handled by UI
        
        # --- PREMIUM STYLE CONFIG ---
        self.camera.background_color = "#0f172a" # Dark Slate (SaaS Look)
        Text.set_default(font="Arial", color=WHITE) # Sans-Serif Default
        
        # Style Constants (Available to AI)
        PRIMARY = "#3b82f6"   # Vibrant Blue
        SECONDARY = "#10b981" # Emerald Green
        ACCENT = "#8b5cf6"    # Violet
        TEXT_COLOR = "#f8fafc" # Off-white

        
        # Main Content
        # Scene 3: Matrix Structure and Applications - Part 4
        # Narration: "They also represent binary relationships, such as friendships in a network. In this layout, a one indicates a connection exists between two people, while a zero indicates no relationship."
        # 1. Define Network Nodes (People)
        # Positions for a diamond shape on the left side
        node_centers = [
            LEFT * 4.5 + UP * 2,    # A (Top)
            LEFT * 2.5,             # B (Right)
            LEFT * 4.5 + DOWN * 2,  # C (Bottom)
            LEFT * 6.5              # D (Left)
        ]
        node_names = ["A", "B", "C", "D"]
        nodes = VGroup()
        node_labels = VGroup()
        for pos, name in zip(node_centers, node_names):
            node = Circle(radius=0.35, color=BLUE, fill_opacity=1, fill_color=BLACK)
            node.move_to(pos)
            lbl = Text(name, font_size=24, color=WHITE).move_to(pos)
            nodes.add(node)
            node_labels.add(lbl)
        # 2. Define Network Edges (Friendships)
        # Connections: A-B, B-C, C-D, D-A, A-C (A diagonal connection)
        # Indices: 0-1, 1-2, 2-3, 3-0, 0-2
        connectivity = [(0, 1), (1, 2), (2, 3), (3, 0), (0, 2)]
        edges = VGroup()
        edge_map = {} # To store reference for highlighting later
        for u, v in connectivity:
            p1 = node_centers[u]
            p2 = node_centers[v]
            edge = Line(p1, p2, color=GREY, stroke_width=4)
            edge.set_z_index(-1) # Ensure lines are behind nodes
            edges.add(edge)
            edge_map[(u, v)] = edge
            edge_map[(v, u)] = edge # Bidirectional lookup
        network_group = VGroup(edges, nodes, node_labels)
        # 3. Define Matrix Structure (The Layout)
        matrix_origin = RIGHT * 3.5
        cell_side = 0.7
        grid_squares = VGroup()
        row_headers = VGroup()
        col_headers = VGroup()
        matrix_values = VGroup()
        ones_group = VGroup() # For separate animation
        zeros_group = VGroup()
        # Create Grid and Headers
        for i in range(4):
            # Row Header
            r_head = Text(node_names[i], font_size=24, color=BLUE)
            r_head.move_to(matrix_origin + UP * (1.5 - i) * cell_side + LEFT * 2.5 * cell_side)
            row_headers.add(r_head)
            # Col Header
            c_head = Text(node_names[i], font_size=24, color=BLUE)
            c_head.move_to(matrix_origin + UP * 2.5 * cell_side + RIGHT * (i - 1.5) * cell_side)
            col_headers.add(c_head)
            for j in range(4):
                pos = matrix_origin + UP * (1.5 - i) * cell_side + RIGHT * (j - 1.5) * cell_side
                # Grid Cell
                sq = Square(side_length=cell_side, color=BLUE_E, stroke_width=2)
                sq.move_to(pos)
                grid_squares.add(sq)
                # Determine Value (1 if connected, 0 otherwise)
                is_connected = False
                if i != j: # No self loops
                    if (i, j) in connectivity or (j, i) in connectivity:
                        is_connected = True
                val_str = "1" if is_connected else "0"
                val_color = GREEN if is_connected else GREY
                val_text = Text(val_str, font_size=28, color=val_color)
                val_text.move_to(pos)
                matrix_values.add(val_text)
                if is_connected:
                    ones_group.add(val_text)
                else:
                    zeros_group.add(val_text)
        matrix_group = VGroup(grid_squares, row_headers, col_headers, matrix_values)
        # --- ANIMATION SEQUENCE (approx 12.3s) ---
        # 1. Draw Network (0s - 3s)
        self.play(
            Create(nodes),
            Write(node_labels),
            run_time=1.5
        )
        self.play(
            Create(edges),
            run_time=1.5
        )
        # 2. Transition to Matrix Grid (3s - 5s)
        self.play(
            Create(grid_squares),
            Write(row_headers),
            Write(col_headers),
            run_time=2.0
        )
        # 3. Fill Values (5s - 8s)
        # "A one indicates a connection..."
        self.play(Write(ones_group), run_time=1.5)
        # "...while a zero indicates no relationship."
        self.play(FadeIn(zeros_group), run_time=1.5)
        # 4. Highlight specific connection A-B (8s - 12s)
        # Identify objects to highlight
        target_edge = edge_map[(0, 1)] # Connection A-B
        target_cell_1 = matrix_values[0 * 4 + 1] # Row A, Col B
        target_cell_2 = matrix_values[1 * 4 + 0] # Row B, Col A
        # Highlight animation
        self.play(
            target_edge.animate.set_color(YELLOW).set_stroke_width(8),
            target_cell_1.animate.set_color(YELLOW).scale(1.3),
            target_cell_2.animate.set_color(YELLOW).scale(1.3),
            run_time=1.5
        )
        # Hold for viewer to process
        self.wait(2.8)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 12.308
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
