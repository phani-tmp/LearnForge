
from manim import *
import numpy as np
import random
import math

class MyScene(MovingCameraScene):
    def construct(self):
        # Header setup
        header = Text("SLO 1: The Problem with Recurr", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Create the RNN nodes (Circles with vertical lines representing vectors)
        rnn_group = VGroup()
        nodes = VGroup()
        vectors = VGroup()
        arrows = VGroup()
        # Create 6 time steps
        for i in range(6):
            # The Node
            node = Circle(radius=0.5, color=BLUE, fill_opacity=0.2, fill_color=BLUE_E)
            # The Vector (3 vertical lines inside)
            vector = VGroup(
                Line(UP * 0.3, DOWN * 0.3, color=YELLOW),
                Line(UP * 0.3, DOWN * 0.3, color=YELLOW),
                Line(UP * 0.3, DOWN * 0.3, color=YELLOW)
            ).arrange(RIGHT, buff=0.1)
            # Group node and vector
            unit = VGroup(node, vector).shift(RIGHT * 1.6 * i)
            nodes.add(node)
            vectors.add(vector)
            # Add arrow connecting previous to current
            if i > 0:
                arrow = Arrow(
                    start=LEFT, end=RIGHT, 
                    buff=0.1, 
                    color=WHITE, 
                    max_tip_length_to_length_ratio=0.2
                )
                # Position arrow exactly between the previous circle and current circle
                arrow.put_start_and_end_on(
                    nodes[i-1].get_right() + RIGHT*0.1, 
                    node.get_left() - RIGHT*0.1
                )
                arrows.add(arrow)
            rnn_group.add(unit)
        # Center the RNN chain and move to the left
        rnn_group.add(arrows)
        rnn_group.move_to(LEFT * 2)
        # Create the GPU Grid (8x8)
        gpu_grid = VGroup()
        grid_size = 8
        square_size = 0.3
        for r in range(grid_size):
            for c in range(grid_size):
                sq = Square(side_length=square_size)
                sq.set_stroke(width=1, color=GREY)
                sq.set_fill(BLACK, opacity=1)
                sq.move_to(np.array([c * square_size, -r * square_size, 0]))
                gpu_grid.add(sq)
        # Position GPU grid to the right
        gpu_grid.move_to(RIGHT * 4.5)
        gpu_label = Text("GPU Cores", font_size=24, color=GREY_A).next_to(gpu_grid, UP, buff=0.2)
        gpu_sub = Text("(Parallelism Wasted)", font_size=16, color=RED).next_to(gpu_grid, DOWN, buff=0.2)
        # Labels for the scene
        title = Text("Sequential Dependency", font_size=36).to_edge(UP)
        memory_label = Text("Memory Decay", font_size=24, color=YELLOW).next_to(nodes[0], DOWN, buff=0.5)
        memory_label.set_opacity(0) # Hide initially
        # --- ANIMATION SEQUENCE (Total approx 18.7s) ---
        # 1. Setup (2.0s)
        self.play(
            Write(title),
            FadeIn(rnn_group, shift=UP),
            Create(gpu_grid),
            Write(gpu_label),
            run_time=2
        )
        # 2. Sequential Processing Loop
        # We iterate through the nodes. For each node, we light up ONE gpu core.
        # As we progress, the first node (memory) fades.
        step_time = 2.5 # Time per step logic
        for i in range(6):
            current_node = nodes[i]
            current_vector = vectors[i]
            # Select a single GPU core to activate (diagonal for visual variety)
            active_core = gpu_grid[i * 9 % 64] 
            # Pulse Animation
            # A. Activate Node and ONE GPU core (0.5s)
            self.play(
                current_node.animate.set_stroke(color=YELLOW, width=6).set_fill(opacity=0.5),
                active_core.animate.set_fill(GREEN, opacity=1).set_stroke(color=GREEN_A),
                run_time=0.5
            )
            # B. Show "Computation" happening (Wait) + Memory Decay Logic (1.5s)
            # If we are past the 2nd step, start fading the first vector significantly
            animations = []
            # Reset previous GPU core (it finishes its job)
            if i > 0:
                prev_core = gpu_grid[(i-1) * 9 % 64]
                animations.append(prev_core.animate.set_fill(BLACK, opacity=1).set_stroke(color=GREY))
                # Reset previous node highlight
                animations.append(nodes[i-1].animate.set_stroke(color=BLUE, width=4).set_fill(opacity=0.2))
            # Memory Decay Logic:
            # As i increases, vector at index 0 gets more transparent/grey
            if i == 2:
                # Introduce the label
                animations.append(FadeIn(memory_label))
                animations.append(vectors[0].animate.set_color(GREY_B).set_opacity(0.8))
            elif i == 3:
                animations.append(vectors[0].animate.set_opacity(0.5))
                animations.append(vectors[1].animate.set_color(GREY_B).set_opacity(0.8))
            elif i >= 4:
                animations.append(vectors[0].animate.set_opacity(0.2)) # Nearly gone
                animations.append(vectors[1].animate.set_opacity(0.5))
            # Add a little "wasted potential" flash on the rest of the GPU?
            # No, keep it dark to emphasize the waste.
            self.play(*animations, run_time=1.0)
            # C. Move to next (Activate arrow) (0.5s)
            if i < 5:
                self.play(
                    arrows[i].animate.set_color(YELLOW),
                    run_time=0.5
                )
                # Reset arrow color immediately after flow passes
                self.play(arrows[i].animate.set_color(WHITE), run_time=0.1)
            else:
                # Final pause for the last node
                self.wait(0.5)
        # 3. Conclusion / Emphasis (Remaining time ~1.5s)
        # Show the first vector is basically ghosted and GPU was mostly idle
        self.play(
            Write(gpu_sub),
            vectors[0].animate.set_opacity(0.1), # Ghosted
            nodes[0].animate.set_stroke(opacity=0.3),
            run_time=1.5
        )
        self.wait(0.2)
        
        # Dynamic Duration Hold
        # We wait for the specific audio duration passed by the engine
        self.wait(18.688)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
