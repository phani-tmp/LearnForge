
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
        # Setup: Create the futuristic brain/neural network structure
        # We will use a procedural generation approach for the "brain" using Dots and Lines
        # to represent parameters and connections.
        # 1. GENERATE THE NETWORK (The "Brain")
        nodes = VGroup()
        edges = VGroup()
        active_nodes = VGroup()
        active_edges = VGroup()
        # Create a cloud of nodes (Dots) in a roughly brain-like shape (elliptical)
        # We use a fixed seed for reproducibility.
        random.seed(42)
        # Parameters for generation
        num_nodes = 80
        brain_width = 5
        brain_height = 3.5
        node_positions = []
        for _ in range(num_nodes):
            # Random polar coordinates for organic shape
            angle = random.uniform(0, 2 * PI)
            # Bias radius to fill the center but keep boundaries
            radius = random.uniform(0, 1) ** 0.5
            x = radius * brain_width * 0.5 * np.cos(angle) * random.uniform(0.8, 1.2)
            y = radius * brain_height * 0.5 * np.sin(angle) * random.uniform(0.8, 1.2)
            dot = Dot(point=[x, y, 0], radius=0.06, color=BLUE_E)
            nodes.add(dot)
            node_positions.append([x, y, 0])
        # Create connections (Lines) between nearby nodes to form the mesh
        for i in range(num_nodes):
            for j in range(i + 1, num_nodes):
                dist = np.linalg.norm(np.array(node_positions[i]) - np.array(node_positions[j]))
                if dist < 1.2: # Threshold for connection
                    line = Line(node_positions[i], node_positions[j], stroke_width=0.5, stroke_opacity=0.3, color=BLUE_E)
                    edges.add(line)
        brain_group = VGroup(edges, nodes)
        brain_group.move_to(ORIGIN)
        # 2. DEFINE ACTIVE EXPERTS (MoE Logic)
        # Select specific clusters to be the "Active Experts"
        expert_centers = [
            np.array([-1.5, 1.0, 0]), # Top Left Expert
            np.array([1.5, -0.5, 0]), # Bottom Right Expert
            np.array([0, -1.2, 0])    # Bottom Center Expert
        ]
        active_indices = set()
        for idx, pos in enumerate(node_positions):
            point = np.array(pos)
            for center in expert_centers:
                if np.linalg.norm(point - center) < 1.0:
                    active_indices.add(idx)
        # Create the "Active" version of the network for the transformation
        highlighted_nodes = VGroup()
        highlighted_edges = VGroup()
        for idx, dot in enumerate(nodes):
            if idx in active_indices:
                # These are the "Experts" - Bright and Big
                new_dot = Dot(point=dot.get_center(), radius=0.1, color=YELLOW)
                highlighted_nodes.add(new_dot)
            else:
                # Inactive parameters - Dim and Small
                new_dot = Dot(point=dot.get_center(), radius=0.04, color=GREY_E, fill_opacity=0.3)
                highlighted_nodes.add(new_dot)
        # Highlight edges connected to active nodes
        for edge in edges:
            start = edge.get_start()
            end = edge.get_end()
            # Check if this edge connects two active regions (rough approximation)
            is_active_edge = False
            for center in expert_centers:
                if np.linalg.norm(start - center) < 1.2 and np.linalg.norm(end - center) < 1.2:
                    is_active_edge = True
                    break
            if is_active_edge:
                new_edge = Line(start, end, stroke_width=2, color=YELLOW_E, stroke_opacity=0.8)
                highlighted_edges.add(new_edge)
            else:
                new_edge = Line(start, end, stroke_width=0.2, color=GREY_E, stroke_opacity=0.1)
                highlighted_edges.add(new_edge)
        active_brain_group = VGroup(highlighted_edges, highlighted_nodes)
        # 3. TEXT ELEMENTS
        text_param_count = Text("671 Billion Parameters", font_size=42, color=BLUE_A)
        text_param_count.to_edge(UP)
        text_active_count = Text("Only 37B Active!", font_size=42, color=YELLOW)
        text_active_count.move_to(text_param_count.get_center())
        moe_label = Text("Mixture-of-Experts", font_size=24, color=TEAL)
        moe_label.next_to(brain_group, DOWN, buff=0.5)
        # 4. TOKEN (Data Packet)
        token = Dot(radius=0.15, color=WHITE)
        token.move_to(LEFT * 6) # Start off screen
        # 5. ANIMATION SEQUENCE (Target: ~25s)
        # [0s - 4s] Introduce the massive model
        self.play(
            Create(edges, lag_ratio=0.01),
            Create(nodes, lag_ratio=0.1),
            run_time=3
        )
        self.play(
            Write(text_param_count),
            FadeIn(moe_label, shift=UP),
            run_time=1
        )
        # [4s - 8s] Show the scale (pulsing)
        self.play(
            brain_group.animate.scale(1.05).set_color(BLUE),
            rate_func=there_and_back,
            run_time=2
        )
        self.wait(2)
        # [8s - 12s] Token enters
        # Move token to the "input" of the brain (left side)
        token_path = Line(LEFT*6, LEFT*2)
        self.play(
            FadeIn(token),
            MoveAlongPath(token, token_path),
            run_time=2,
            rate_func=smooth # Replaced 'ease_out_sine' with 'smooth' to fix NameError
        )
        # Token merges into the brain
        self.play(
            token.animate.move_to(ORIGIN).set_opacity(0),
            Flash(ORIGIN, color=WHITE, line_length=0.5, num_lines=12),
            run_time=1
        )
        # [12s - 18s] The MoE Activation (The "Twist")
        # Transform the dense blue brain into the selective yellow expert brain
        self.play(
            ReplacementTransform(brain_group, active_brain_group),
            ReplacementTransform(text_param_count, text_active_count),
            run_time=2.5,
            rate_func=smooth
        )
        # Add speed lines to emphasize efficiency
        speed_lines = VGroup()
        for _ in range(12):
            angle = random.uniform(0, 2*PI)
            start = np.array([np.cos(angle)*2, np.sin(angle)*2, 0])
            end = np.array([np.cos(angle)*4, np.sin(angle)*4, 0])
            line = Line(start, end, color=YELLOW, stroke_opacity=0)
            speed_lines.add(line)
        self.play(
            LaggedStart(
                *[
                    line.animate.set_stroke(opacity=0.8, width=3).set_stroke(opacity=0)
                    for line in speed_lines
                ],
                lag_ratio=0.1
            ),
            Wiggle(text_active_count, scale_value=1.1),
            run_time=3.5
        )
        # [18s - 25.364s] Hold and narration sync
        # Highlight specific clusters to show "Genius Math Experts" vs "Others"
        # We just pulse the active nodes
        self.play(
            highlighted_nodes.animate.set_color(RED_A),
            run_time=1
        )
        self.play(
            highlighted_nodes.animate.set_color(YELLOW),
            run_time=1
        )
        # Final hold for narration about "stadium of geniuses"
        self.wait(5.364)
        # Cleanup (Optional, but good practice)
        self.play(FadeOut(VGroup(active_brain_group, text_active_count, moe_label)), run_time=1)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 25.364
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
