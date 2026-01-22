
from manim import *
import numpy as np
import random
import math

class MyScene(MovingCameraScene):
    def construct(self):
        # Header setup
        header = Text("SLO 1: The Bottleneck of Seque", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Setup the scene elements
        # 1. GPU Grid (Top)
        grid_size = 16
        square_size = 0.15
        padding = 0.02
        gpu_grid = VGroup()
        for _ in range(grid_size * grid_size):
            sq = Square(side_length=square_size)
            sq.set_stroke(color=GRAY, width=1, opacity=0.3)
            sq.set_fill(color=BLACK, opacity=1)
            gpu_grid.add(sq)
        gpu_grid.arrange_in_grid(rows=grid_size, cols=grid_size, buff=padding)
        gpu_grid.to_edge(UP, buff=0.5)
        gpu_label = Text("Parallel GPU Threads (Mostly Idle)", font_size=24, color=GRAY)
        gpu_label.next_to(gpu_grid, UP, buff=0.2)
        # 2. RNN Chain (Bottom)
        num_nodes = 6
        nodes = VGroup()
        arrows = VGroup()
        node_labels = VGroup()
        # Create nodes and arrows
        for i in range(num_nodes):
            # Node
            node = Circle(radius=0.35, color=BLUE, fill_opacity=0.2)
            label = Text(f"h{i+1}", font_size=20, color=WHITE).move_to(node.get_center())
            nodes.add(node)
            node_labels.add(label)
            # Arrow (except for the last one)
            if i < num_nodes - 1:
                arrow = Arrow(start=LEFT, end=RIGHT, buff=0, color=GRAY, stroke_width=3, max_tip_length_to_length_ratio=0.15)
                arrows.add(arrow)
        # Arrange horizontally
        chain_group = VGroup(nodes, arrows).arrange(RIGHT, buff=1.0)
        chain_group.to_edge(DOWN, buff=1.5)
        # Fix arrow positions after arrange
        for i, arrow in enumerate(arrows):
            arrow.put_start_and_end_on(nodes[i].get_right() + RIGHT*0.05, nodes[i+1].get_left() - LEFT*0.05)
        # Dependency Text
        dep_text = Text("h_t = f(h_{t-1})", font_size=32, color=RED)
        dep_text.next_to(arrows[1], UP, buff=0.5)
        blocking_label = Text("Blocking Dependency", font_size=24, color=RED_A)
        blocking_label.next_to(dep_text, UP, buff=0.1)
        # ANIMATION SEQUENCE ---------------------------------------------------------
        # 1. Setup (1.5s)
        self.play(
            FadeIn(gpu_grid, lag_ratio=0.1),
            Write(gpu_label),
            FadeIn(nodes),
            FadeIn(node_labels),
            FadeIn(arrows),
            run_time=1.5
        )
        # 2. Sequential Processing Loop (9.0s)
        # Simulate time steps. For each step, light up ONE gpu square, then move to next.
        active_gpu_idx = 0 
        for i in range(num_nodes):
            # Determine elements to animate
            current_node = nodes[i]
            current_gpu_sq = gpu_grid[active_gpu_idx] # Always using the first thread to show bottleneck
            # Visual cues for processing
            node_flash = current_node.animate(run_time=0.5).set_fill(color=YELLOW, opacity=0.8).set_stroke(color=YELLOW)
            gpu_flash = current_gpu_sq.animate(run_time=0.2).set_fill(color=YELLOW, opacity=1)
            gpu_dim = current_gpu_sq.animate(run_time=0.5).set_fill(color=BLACK, opacity=1)
            # Animate Arrow flow if not first node
            if i > 0:
                prev_arrow = arrows[i-1]
                self.play(
                    ShowPassingFlash(prev_arrow.copy().set_color(YELLOW), time_width=0.5),
                    run_time=0.8
                )
            # "Calculation" happens here
            self.play(
                node_flash,
                gpu_flash,
                run_time=0.4
            )
            # Reset node and GPU (step complete)
            self.play(
                current_node.animate.set_fill(color=BLUE, opacity=0.2).set_stroke(color=BLUE),
                gpu_dim,
                run_time=0.3
            )
        # 3. Highlight Bottleneck (4.0s)
        # Flash arrows red to show the constraint
        self.play(
            arrows.animate.set_color(RED),
            Write(dep_text),
            run_time=1.5
        )
        self.play(
            FadeIn(blocking_label, shift=UP*0.2),
            Indicate(dep_text, color=RED),
            run_time=1.5
        )
        # 4. Final Idle Emphasis (3.5s)
        # Highlight the empty grid vs the linear chain
        rect_surround_grid = Rectangle(width=gpu_grid.width + 0.2, height=gpu_grid.height + 0.2, color=YELLOW)
        rect_surround_grid.move_to(gpu_grid.get_center())
        idle_text = Text("99% Idle Resources", font_size=36, color=YELLOW)
        idle_text.move_to(gpu_grid.get_center())
        self.play(
            Create(rect_surround_grid),
            gpu_grid.animate.set_opacity(0.1),
            Write(idle_text),
            run_time=2.0
        )
        self.wait(1.5)
        
        # Dynamic Duration Hold
        # We wait for the specific audio duration passed by the engine
        self.wait(17.992)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
