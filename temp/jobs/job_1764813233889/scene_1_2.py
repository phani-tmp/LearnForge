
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
        # Create main groups
        separator = Line(UP * 3.5, DOWN * 3.5, color=GREY)
        # --- LEFT SIDE: PARALLEL (Ideal but impossible for RNNs) ---
        left_title = Text("Parallel Processing", font_size=24, color=BLUE).move_to(UL * 1.5 + RIGHT * 1.5 + UP * 0.5)
        left_blocks = VGroup(*[
            Square(side_length=0.6, fill_opacity=0.8, fill_color=BLUE, color=BLUE_E) 
            for _ in range(5)
        ])
        left_blocks.arrange(RIGHT, buff=0.15)
        left_blocks.move_to(LEFT * 3.5)
        # Red Cross for the left side
        cross_line1 = Line(DL, UR).scale(1.5)
        cross_line2 = Line(UL, DR).scale(1.5)
        red_cross = VGroup(cross_line1, cross_line2).set_color(RED).move_to(left_blocks)
        # --- RIGHT SIDE: SEQUENTIAL (RNN Reality) ---
        right_title = Text("Sequential (RNN)", font_size=24, color=GREEN).move_to(UR * 1.5 + LEFT * 1.5 + UP * 0.5)
        right_blocks = VGroup(*[
            Square(side_length=0.6, fill_opacity=0.8, fill_color=GREEN, color=GREEN_E) 
            for _ in range(5)
        ])
        right_blocks.arrange(RIGHT, buff=0.6) # Larger buff for arrows
        right_blocks.move_to(RIGHT * 3.5)
        # Arrows connecting the sequence
        arrows = VGroup()
        for i in range(4):
            arrow = Arrow(
                start=right_blocks[i].get_right(), 
                end=right_blocks[i+1].get_left(), 
                buff=0.1, 
                max_tip_length_to_length_ratio=0.5,
                color=WHITE
            )
            arrows.add(arrow)
        # --- DOWN: GPU BOTTLENECK ---
        # GPU Geometric Representation
        gpu_rect = Rectangle(width=3, height=1.5, color=GREY, fill_opacity=0.2)
        gpu_cores = VGroup(*[
            Square(side_length=0.2, fill_opacity=0.4, fill_color=TEAL, stroke_width=1) 
            for _ in range(12)
        ]).arrange_in_grid(rows=3, cols=4, buff=0.15).move_to(gpu_rect)
        gpu_label = Text("GPU Resources", font_size=20, color=GREY_A).next_to(gpu_rect, DOWN, buff=0.1)
        gpu_group = VGroup(gpu_rect, gpu_cores, gpu_label).move_to(DOWN * 2.5)
        # Clock Icon
        clock_circle = Circle(radius=0.3, color=YELLOW)
        clock_hand = Line(ORIGIN, UP * 0.2, color=YELLOW)
        clock = VGroup(clock_circle, clock_hand).next_to(gpu_group, RIGHT, buff=0.5)
        # --- ANIMATION SEQUENCE ---
        # 1. Setup Split Screen (1.5s)
        self.play(
            Create(separator),
            Write(left_title),
            Write(right_title),
            run_time=1.5
        )
        # 2. Show Ideal Parallelism & Reject it (2.0s)
        self.play(FadeIn(left_blocks, shift=UP * 0.5), run_time=0.8)
        self.wait(0.2)
        self.play(Create(red_cross), run_time=0.5)
        self.play(left_blocks.animate.set_opacity(0.3), run_time=0.5)
        # 3. Show Sequential Process (Slowly) + GPU Idle (6.0s)
        # First block appears
        self.play(FadeIn(right_blocks[0], scale=0.5), run_time=0.5)
        # Bring in GPU visuals
        self.play(FadeIn(gpu_group), FadeIn(clock), run_time=1.0)
        # Process the sequence step-by-step
        for i in range(4):
            # Animate arrow and next block
            self.play(
                Create(arrows[i]),
                run_time=0.6
            )
            # Rotate clock hand to show waiting/bottleneck
            self.play(
                Rotate(clock_hand, angle=-PI/2, about_point=clock_circle.get_center()),
                FadeIn(right_blocks[i+1], scale=0.5),
                # Pulse the GPU cores to show they are underutilized (fading in and out)
                gpu_cores.animate.set_opacity(0.2 if i % 2 == 0 else 0.5),
                run_time=0.8
            )
        # 4. Final Emphasis (2.1s)
        # Show bottleneck text or final state
        bottleneck_text = Text("Bottleneck!", font_size=28, color=RED).next_to(clock, UP)
        self.play(
            Write(bottleneck_text),
            Rotate(clock_hand, angle=-PI*2, about_point=clock_circle.get_center(), rate_func=linear),
            gpu_cores.animate.set_color(GREY), # GPU goes grey/idle
            run_time=2.1
        )
        
        # Dynamic Duration Hold
        # We wait for the specific audio duration passed by the engine
        self.wait(11.612)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
