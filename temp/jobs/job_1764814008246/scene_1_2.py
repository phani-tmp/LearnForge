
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
        # Create the separator line
        separator = Line(UP * 3.5, DOWN * 3.5, color=GREY)
        # Titles
        left_title = Text("RNN (Sequential)", font_size=36, color=BLUE).move_to(UP * 3 + LEFT * 3.5)
        right_title = Text("Parallel Processing", font_size=36, color=TEAL).move_to(UP * 3 + RIGHT * 3.5)
        # Setup Left Side (RNN)
        # Create 4 squares representing time steps
        left_boxes = VGroup(*[
            Square(side_length=1, color=BLUE) for _ in range(4)
        ]).arrange(RIGHT, buff=0.5).move_to(LEFT * 3.5)
        # Labels for time steps (t=1, t=2, etc)
        left_labels = VGroup(*[
            Text(f"t={i+1}", font_size=20).next_to(box, DOWN) 
            for i, box in enumerate(left_boxes)
        ])
        # Setup Right Side (Parallel)
        right_boxes = left_boxes.copy().move_to(RIGHT * 3.5)
        right_labels = VGroup(*[
            Text(f"t={i+1}", font_size=20).next_to(box, DOWN) 
            for i, box in enumerate(right_boxes)
        ])
        # Workers (Triangles representing computation)
        # Right side workers (all at once)
        right_workers = VGroup(*[
            Triangle(color=YELLOW, fill_opacity=1).scale(0.3).rotate(PI).next_to(box, UP)
            for box in right_boxes
        ])
        # Initial Scene Setup
        self.play(
            Create(separator),
            Write(left_title),
            Write(right_title),
            FadeIn(left_boxes),
            FadeIn(left_labels),
            FadeIn(right_boxes),
            FadeIn(right_labels),
            run_time=1.5
        )
        # ANIMATION PHASE: Comparison
        # Narration: "This sequential dependency creates a significant computational bottleneck."
        # 1. Parallel Execution (Right Side) - Happens Instantly
        # All workers appear and boxes turn green simultaneously
        self.play(
            FadeIn(right_workers, shift=DOWN * 0.5),
            right_boxes.animate.set_fill(GREEN, opacity=0.5),
            run_time=1.0
        )
        # 2. Sequential Execution (Left Side) - Happens Step-by-Step
        # Narration: "Because the future depends on the immediate past..."
        left_worker = Triangle(color=YELLOW, fill_opacity=1).scale(0.3).rotate(PI)
        dependency_arrows = VGroup()
        # Step 1
        left_worker.next_to(left_boxes[0], UP)
        self.play(FadeIn(left_worker), run_time=0.5)
        self.play(left_boxes[0].animate.set_fill(GREEN, opacity=0.5), run_time=0.5)
        # Loop for steps 2, 3, 4
        for i in range(3):
            # Create dependency arrow from current to next
            arrow = Arrow(
                start=left_boxes[i].get_center(), 
                end=left_boxes[i+1].get_center(), 
                color=RED, 
                buff=0.5,
                stroke_width=3
            )
            dependency_arrows.add(arrow)
            # Move worker and process next
            self.play(
                Create(arrow),
                left_worker.animate.next_to(left_boxes[i+1], UP),
                run_time=0.8
            )
            self.play(
                left_boxes[i+1].animate.set_fill(GREEN, opacity=0.5),
                run_time=0.4
            )
        # Narration: "...the network cannot parallelize operations across the sequence."
        # 3. The Limitation (Big Red X)
        cross_lines = VGroup(
            Line(UR, DL).scale(2),
            Line(UL, DR).scale(2)
        ).set_color(RED).set_stroke(width=8).move_to(right_boxes.get_center())
        not_possible_text = Text("Impossible for RNNs", color=RED, font_size=24)
        not_possible_text.next_to(cross_lines, DOWN)
        self.play(
            Create(cross_lines),
            FadeIn(not_possible_text),
            right_workers.animate.set_opacity(0.3), # Dim the parallel workers
            right_boxes.animate.set_opacity(0.3),
            run_time=1.5
        )
        self.wait(2)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 12.092
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
