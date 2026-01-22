
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("SLO 1: The Bottleneck of Recur", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Setup main objects
        nodes = VGroup()
        num_initial_nodes = 6
        node_radius = 0.3
        spacing = 1.2
        # Create initial chain of nodes (Hidden States)
        for i in range(num_initial_nodes):
            node = Circle(radius=node_radius, color=BLUE, fill_opacity=0.5)
            node.move_to(LEFT * 4 + RIGHT * i * spacing)
            nodes.add(node)
        # Create connections (Arrows)
        arrows = VGroup()
        for i in range(num_initial_nodes - 1):
            arrow = Arrow(
                start=nodes[i].get_right(),
                end=nodes[i+1].get_left(),
                buff=0.1,
                color=GREY,
                stroke_width=3,
                max_tip_length_to_length_ratio=0.15
            )
            arrows.add(arrow)
        # Create 4x4 Weight Matrix Visual
        matrix_grid = VGroup()
        for r in range(4):
            for c in range(4):
                sq = Square(side_length=0.15, color=GREEN, fill_opacity=0.8)
                sq.move_to(np.array([c * 0.2, r * 0.2, 0]))
                matrix_grid.add(sq)
        matrix_grid.center()
        matrix_label = Text("W", font_size=24).next_to(matrix_grid, RIGHT, buff=0.1)
        weight_matrix = VGroup(matrix_grid, matrix_label)
        # Initial Scene Setup
        self.play(FadeIn(nodes), FadeIn(arrows), run_time=1.5)
        # Animation: Sequential Processing (Nodes 0 to 3)
        # Shows the bottleneck: Wait for calculation -> Move to next
        for i in range(3):
            # Position matrix above current node
            target_pos = nodes[i].get_top() + UP * 0.8
            if i == 0:
                weight_matrix.move_to(target_pos)
                self.play(FadeIn(weight_matrix), run_time=0.5)
            else:
                self.play(weight_matrix.animate.move_to(target_pos), run_time=0.3)
            # "Calculation" flash
            self.play(
                matrix_grid.animate.set_color(YELLOW),
                nodes[i].animate.set_color(YELLOW).set_fill(opacity=1),
                run_time=0.3
            )
            self.play(matrix_grid.animate.set_color(GREEN), run_time=0.2)
            # Activate arrow to next
            if i < len(arrows):
                self.play(
                    arrows[i].animate.set_color(YELLOW),
                    run_time=0.3
                )
        # Phase 2: Scaling Up and Locking
        # Zoom out to show the "Long Chain"
        self.play(
            self.camera.frame.animate.scale(1.8).move_to(RIGHT * 2),
            FadeOut(weight_matrix),
            run_time=1.5
        )
        # Extend the chain visually to 20 nodes (representing 100)
        extended_nodes = VGroup()
        extended_arrows = VGroup()
        start_x = nodes[-1].get_center()[0]
        for i in range(14): # Add 14 more to make 20 total
            new_node = Circle(radius=node_radius, color=BLUE, fill_opacity=0.5)
            new_node.move_to(RIGHT * (start_x + (i + 1) * spacing))
            extended_nodes.add(new_node)
            new_arrow = Arrow(
                start=nodes[-1].get_right() if i == 0 else extended_nodes[i-1].get_right(),
                end=new_node.get_left(),
                buff=0.1,
                color=GREY,
                stroke_width=3
            )
            extended_arrows.add(new_arrow)
        self.play(
            FadeIn(extended_nodes), 
            FadeIn(extended_arrows), 
            run_time=1.0
        )
        # Visualize "Locks" on future nodes (Cannot parallelize)
        locks = VGroup()
        for node in extended_nodes[5:]: # Lock nodes further down
            # Make a simple lock icon using Square and Rectangle
            lock_body = Square(side_length=0.4, color=RED, fill_opacity=0.8)
            lock_shackle = Rectangle(height=0.3, width=0.2, color=RED, stroke_width=4).move_to(lock_body.get_top() + UP*0.1)
            lock_group = VGroup(lock_shackle, lock_body).move_to(node.get_center())
            locks.add(lock_group)
        lock_text = Text("Sequential Dependency", font_size=36, color=RED)
        lock_text.next_to(locks, UP, buff=1)
        self.play(FadeIn(locks), FadeIn(lock_text), run_time=1.0)
        # Phase 3: Memory Accumulation
        # Create Memory Bar Graph
        mem_axes = Axes(
            x_range=[0, 1, 1],
            y_range=[0, 10, 2],
            x_length=1,
            y_length=5,
            axis_config={"include_numbers": False, "tip_shape": Arrow}
        ).to_edge(LEFT).shift(LEFT) # Shift left to account for zoom
        mem_label = Text("Memory\nStored", font_size=30).next_to(mem_axes, UP)
        mem_bar = Rectangle(width=0.8, height=0.1, color=BLUE, fill_opacity=1)
        mem_bar.move_to(mem_axes.c2p(0.5, 0), aligned_edge=DOWN)
        self.play(
            Create(mem_axes), 
            Write(mem_label),
            FadeIn(mem_bar),
            run_time=1.0
        )
        # Rapid processing of remaining nodes + Memory Fill
        # We animate the pulse moving fast through the chain, while memory fills
        remaining_nodes = VGroup(*nodes[3:], *extended_nodes)
        total_steps = len(remaining_nodes)
        # Animate pulse and memory growth simultaneously
        self.play(
            # 1. Pulse travels right
            LaggedStart(
                *[
                    node.animate.set_color(YELLOW).set_fill(opacity=1)
                    for node in remaining_nodes
                ],
                lag_ratio=0.1,
                run_time=4.0
            ),
            # 2. Locks disappear as pulse reaches them
            FadeOut(locks, run_time=4.0, rate_func=linear),
            # 3. Memory Bar grows and turns RED (BPTT cost)
            mem_bar.animate.stretch_to_fit_height(5, about_edge=DOWN).set_color(RED),
            run_time=4.0
        )
        # Final Pause
        bptt_text = Text("Backprop Through Time Cost", font_size=36, color=RED)
        bptt_text.next_to(mem_bar, RIGHT, buff=0.5)
        self.play(Write(bptt_text), run_time=1.0)
        self.wait(1)
        
        # Dynamic Duration Hold
        # We wait for the specific audio duration passed by the engine
        self.wait(17.632)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
