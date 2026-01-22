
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
        # Scene 6: Optimization: Absorbed Matrix Multiplications
        # Duration: ~15.5 seconds
        # 1. Setup Objects
        # Vectors representing compressed latents (c_Q and c_KV)
        # Using VGroup and Rectangles to build vectors manually (No LaTeX/Matrix class)
        def create_vector(color, label_text, x_pos):
            # Create a vertical stack of rectangles
            rects = VGroup(*[
                Rectangle(height=0.6, width=0.6, fill_color=color, fill_opacity=0.5, stroke_color=WHITE, stroke_width=2)
                for _ in range(4)
            ]).arrange(DOWN, buff=0)
            # Label
            label = Text(label_text, font_size=24, color=color).next_to(rects, UP, buff=0.3)
            group = VGroup(rects, label)
            group.move_to(RIGHT * x_pos)
            return group, rects
        # Create c_Q (Query Latent) - Left
        cq_group, cq_rects = create_vector(BLUE, "c_Q", -4)
        # Create c_KV (Key/Value Latent) - Right
        ckv_group, ckv_rects = create_vector(GREEN, "c_KV", 4)
        # Create the Merged/Absorbed Matrix in the center
        # 4x4 Grid representing the absorbed transformation
        matrix_squares = VGroup()
        for i in range(4):
            for j in range(4):
                sq = Square(side_length=0.6, fill_color=TEAL, fill_opacity=0.2, stroke_color=TEAL_A, stroke_width=1)
                matrix_squares.add(sq)
        matrix_squares.arrange_in_grid(rows=4, cols=4, buff=0)
        matrix_group = VGroup(matrix_squares)
        matrix_group.move_to(ORIGIN)
        matrix_label = Text("Absorbed Matrix", font_size=20, color=TEAL).next_to(matrix_group, UP, buff=0.3)
        sub_label = Text("(W_UQ + W_UK)", font_size=16, color=GREY).next_to(matrix_label, DOWN, buff=0.1)
        matrix_full_label = VGroup(matrix_label, sub_label)
        # Result Score (Scalar)
        score_circle = Circle(radius=0.4, color=YELLOW, fill_opacity=0.8).move_to(DOWN * 2.5)
        score_text = Text("Score", font_size=20, color=BLACK).move_to(score_circle.get_center())
        score_group = VGroup(score_circle, score_text)
        score_group.set_opacity(0)
        # "Reduced FLOPs" Label
        flops_label = Text("Reduced FLOPs", font_size=36, color=YELLOW)
        flops_label.move_to(UP * 2.5)
        flops_label.set_opacity(0)
        # 2. Animations
        # Initial Fade In (0s - 2s)
        self.play(
            FadeIn(cq_group, shift=RIGHT),
            FadeIn(ckv_group, shift=LEFT),
            FadeIn(matrix_group, scale=0.5),
            Write(matrix_full_label),
            run_time=2
        )
        # Interaction: Streams of light (2s - 7s)
        # Show lines connecting vectors to matrix directly
        # Simulating the vector-matrix-vector multiplication without expansion
        lines_left = VGroup()
        lines_right = VGroup()
        for i in range(4):
            # Line from c_Q to Matrix row
            l1 = Line(cq_rects[i].get_right(), matrix_squares[i*4].get_left(), color=BLUE_E)
            lines_left.add(l1)
            # Line from c_KV to Matrix row (simplified visual)
            l2 = Line(ckv_rects[i].get_left(), matrix_squares[i*4 + 3].get_right(), color=GREEN_E)
            lines_right.add(l2)
        self.play(
            Create(lines_left),
            Create(lines_right),
            run_time=1.5
        )
        # Pulse light through the system
        # Create tracers
        tracers = VGroup()
        for i in range(4):
            # Left to Center
            t1 = Dot(color=BLUE, radius=0.08).move_to(cq_rects[i].get_center())
            # Right to Center
            t2 = Dot(color=GREEN, radius=0.08).move_to(ckv_rects[i].get_center())
            tracers.add(t1, t2)
        self.add(tracers)
        # Animate tracers moving into the matrix
        target_points = [matrix_squares[i*4 + i].get_center() for i in range(4)] # Diagonal targets for visual simplicity
        # Move tracers into matrix
        self.play(
            *[
                tracers[2*i].animate.move_to(matrix_squares[i*4].get_left()) for i in range(4)
            ] + [
                tracers[2*i+1].animate.move_to(matrix_squares[i*4+3].get_right()) for i in range(4)
            ],
            run_time=1
        )
        # Matrix Glow (Processing)
        self.play(
            matrix_squares.animate.set_fill(TEAL, opacity=0.6),
            FadeOut(tracers),
            run_time=0.5
        )
        # Output Stream (7s - 9s)
        # Streams converging to the score
        output_lines = VGroup()
        for sq in matrix_squares:
            l = Line(sq.get_bottom(), score_circle.get_top(), stroke_opacity=0.3, stroke_width=1, color=YELLOW)
            output_lines.add(l)
        self.play(
            Create(output_lines),
            FadeIn(score_group, shift=UP),
            run_time=1.5
        )
        # 3. Emphasis on Optimization (9s - 13s)
        # Pulse the matrix and the "Reduced FLOPs" text
        self.play(
            FadeIn(flops_label, shift=DOWN),
            matrix_group.animate.set_color(YELLOW),
            run_time=1
        )
        # Pulsing effect
        self.play(
            flops_label.animate.scale(1.2).set_color(RED),
            Indicate(matrix_group, color=YELLOW),
            run_time=1.5
        )
        self.play(
            flops_label.animate.scale(1/1.2).set_color(YELLOW),
            run_time=1.5
        )
        # 4. Conclusion/Hold (13s - 15.5s)
        # Clean up lines to show the clean, compressed state
        self.play(
            FadeOut(lines_left),
            FadeOut(lines_right),
            FadeOut(output_lines),
            matrix_squares.animate.set_fill(TEAL, opacity=0.2),
            matrix_group.animate.set_color(TEAL),
            run_time=2.5
        )
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 15.548
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
