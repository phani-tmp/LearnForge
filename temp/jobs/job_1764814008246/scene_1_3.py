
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
        # Scene: SLO 1: The Limitations of RNNs - Part 3
        # Duration: ~13.5 seconds
        # 1. Setup GPU Graphic (Grid of cores)
        # 2. Setup Data Stream (Sequence of blocks)
        # 3. Setup Clock (Visualizing time cost)
        # 4. Animation: Sequential processing (one core active, others idle)
        # 5. Highlight: "Low Utilization"
        gpu_board = RoundedRectangle(
            corner_radius=0.2,
            height=4.5,
            width=4.5,
            fill_color=GREY_E,
            fill_opacity=1,
            stroke_color=WHITE,
            stroke_width=2
        ).shift(LEFT * 2)
        # Create a 5x5 grid of "cores"
        cores = VGroup()
        for i in range(5):
            for j in range(5):
                core = Square(side_length=0.6)
                core.set_fill(GREY_D, opacity=0.5)
                core.set_stroke(GREY_B, width=1)
                core.move_to(gpu_board.get_center() + np.array([(i-2)*0.8, (j-2)*0.8, 0]))
                cores.add(core)
        # Label for GPU
        gpu_label = Text("GPU Cores", font_size=24, color=WHITE).next_to(gpu_board, UP)
        # The single core that will actually do work (RNN limitation)
        active_core = cores[12] # Center core
        active_core_highlight = active_core.copy().set_fill(GREEN, opacity=0).set_stroke(GREEN, width=4)
        # Data Stream
        data_blocks = VGroup()
        for i in range(5):
            block = Square(side_length=0.5)
            block.set_fill(BLUE, opacity=0.8)
            block.set_stroke(WHITE, width=1)
            label = Text(str(i+1), font_size=20)
            block_group = VGroup(block, label)
            # Position them in a line to the left, waiting to enter
            block_group.move_to(active_core.get_center() + LEFT * (3 + i*0.8))
            data_blocks.add(block_group)
        # Clock
        clock_circle = Circle(radius=0.6, color=WHITE, stroke_width=3).to_edge(UR).shift(DOWN*0.5 + LEFT*0.5)
        clock_ticks = VGroup()
        for i in range(12):
            tick = Line(UP*0.5, UP*0.6).rotate(i*TAU/12, about_point=ORIGIN)
            clock_ticks.add(tick)
        clock_ticks.move_to(clock_circle.get_center())
        hour_hand = Line(ORIGIN, UP*0.3, color=WHITE, stroke_width=3)
        minute_hand = Line(ORIGIN, UP*0.45, color=RED, stroke_width=2)
        hour_hand.move_to(clock_circle.get_center(), aligned_edge=DOWN)
        minute_hand.move_to(clock_circle.get_center(), aligned_edge=DOWN)
        clock_group = VGroup(clock_circle, clock_ticks, hour_hand, minute_hand)
        clock_label = Text("Training Time", font_size=20).next_to(clock_group, DOWN)
        # Text for utilization
        util_text = Text("Low Utilization", font_size=36, color=RED).next_to(gpu_board, DOWN)
        idle_text = Text("Idle Cores", font_size=24, color=GREY_A).move_to(cores[0].get_center()) # Placeholder position
        # Initial Setup Animation (2s)
        self.play(
            FadeIn(gpu_board),
            Create(cores),
            Write(gpu_label),
            run_time=1.5
        )
        self.play(
            FadeIn(data_blocks),
            FadeIn(clock_group),
            Write(clock_label),
            run_time=0.5
        )
        # Start Clock Animation (Updater)
        def rotate_hands(mob, dt):
            # Minute hand spins fast
            mob[3].rotate(-10 * dt, about_point=mob[0].get_center())
            # Hour hand spins slower
            mob[2].rotate(-10/12 * dt, about_point=mob[0].get_center())
        clock_group.add_updater(rotate_hands)
        # Sequential Processing Animation Loop (approx 7s)
        # Move blocks one by one into the center core
        # While moving, emphasize that other cores are doing nothing
        # Create a path for data: Start -> Center -> End (Right side)
        path_start = active_core.get_center() + LEFT * 3
        path_center = active_core.get_center()
        path_end = active_core.get_center() + RIGHT * 3
        # Highlight the active core initially
        self.play(
            active_core.animate.set_fill(GREEN, opacity=0.5).set_stroke(GREEN, width=2),
            run_time=0.5
        )
        # Process 3 blocks to show the bottleneck
        for i in range(3):
            current_block = data_blocks[i]
            # 1. Move to core
            self.play(
                current_block.animate.move_to(path_center),
                rate_func=smooth,
                run_time=0.8
            )
            # 2. "Processing" flash
            self.play(
                Flash(current_block, color=YELLOW, line_length=0.2, flash_radius=0.5),
                active_core.animate.set_fill(YELLOW, opacity=0.8),
                run_time=0.4
            )
            # 3. Move out
            self.play(
                current_block.animate.move_to(path_end).set_opacity(0.5),
                active_core.animate.set_fill(GREEN, opacity=0.5),
                run_time=0.6
            )
            # Shift remaining blocks forward if not the last one
            if i < 4:
                next_blocks = VGroup(*[data_blocks[j] for j in range(i+1, 5)])
                self.play(
                    next_blocks.animate.shift(RIGHT * 0.8), # Shift into "on deck" position
                    run_time=0.2
                )
        # Stop clock
        clock_group.remove_updater(rotate_hands)
        # Highlight Inefficiency (3.5s)
        # Dim the active core, highlight the idle ones
        idle_cores = VGroup(*[c for k, c in enumerate(cores) if k != 12])
        self.play(
            active_core.animate.set_fill(GREY_D, opacity=0.5).set_stroke(GREY_B, width=1),
            idle_cores.animate.set_stroke(RED, width=2).set_fill(RED_E, opacity=0.3),
            Write(util_text),
            run_time=1.5
        )
        # Final narration emphasis
        explanation = Text("Sequential = Slow", font_size=32, color=YELLOW).next_to(clock_group, DOWN, buff=1.0)
        self.play(
            Transform(clock_label, explanation),
            run_time=1.0
        )
        self.wait(1)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 13.436
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
