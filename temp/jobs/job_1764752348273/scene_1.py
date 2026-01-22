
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
    from manim_chemistry import *
except ImportError:
    pass
try:
    from manim_ml.neural_network import NeuralNetwork, FeedForwardLayer
except ImportError:
    pass

class MyScene(MovingCameraScene):
    def construct(self):
        # Header setup
        header = Text("SLO 1: The limitations of Recu", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Setup geometric shapes for 4x1 vectors
        vectors = VGroup()
        labels = VGroup()
        vector_spacing = 2.5
        # Create 5 vectors (t1 to t5)
        for i in range(5):
            # Create a 4x1 column vector using squares
            col_vec = VGroup(*[
                Square(side_length=0.4, stroke_color=BLUE, stroke_width=2, fill_opacity=0.2, fill_color=BLUE_E)
                for _ in range(4)
            ]).arrange(DOWN, buff=0)
            # Position
            col_vec.move_to(LEFT * 5 + RIGHT * (i * vector_spacing))
            # Label
            label = Text(f"t{i+1}", font_size=24, color=WHITE).next_to(col_vec, DOWN, buff=0.2)
            vectors.add(col_vec)
            labels.add(label)
        # Create curved arrows connecting the vectors (Hidden State dependency)
        arrows = VGroup()
        for i in range(4):
            start = vectors[i].get_right()
            end = vectors[i+1].get_left()
            # Rigid curved arrow - Using CurvedArrow for compatibility
            # angle=-0.5 creates a slight downward curve
            arrow = CurvedArrow(
                start, end,
                angle=-0.5,
                color=GREY,
                stroke_width=3
            )
            arrows.add(arrow)
        # 1. SETUP SCENE (Approx 2s)
        self.play(
            LaggedStart(
                *[FadeIn(v, shift=UP*0.5) for v in vectors],
                lag_ratio=0.1
            ),
            Write(labels),
            run_time=1.5
        )
        self.play(Create(arrows), run_time=1.0)
        # 2. THE PARALLEL ATTEMPT (Approx 4s)
        # Create a "Parallel Compute" grid overlay
        grid_lines = VGroup()
        grid_box = Rectangle(width=12, height=3, color=YELLOW, stroke_opacity=0.5).move_to(vectors)
        for x in range(20):
            p1 = grid_box.get_top() + LEFT*6 + RIGHT*x*0.6
            p2 = grid_box.get_bottom() + LEFT*6 + RIGHT*x*0.6
            line = Line(p1, p2)
            line.set_stroke(YELLOW, opacity=0.3, width=1)
            grid_lines.add(line)
        parallel_text = Text("Parallel Compute Attempt", font_size=36, color=YELLOW).next_to(grid_box, UP)
        self.play(
            Create(grid_box),
            FadeIn(grid_lines),
            Write(parallel_text),
            run_time=1.0
        )
        # Visual Metaphor: The grid fails/shatters because of sequential dependency
        self.wait(0.5)
        failure_text = Text("FAIL: Sequential Dependency", font_size=36, color=RED).move_to(parallel_text)
        # Turn grid red and shatter
        self.play(
            grid_box.animate.set_color(RED),
            grid_lines.animate.set_color(RED),
            Transform(parallel_text, failure_text),
            run_time=0.5
        )
        # Shatter effect: Lines fly off randomly
        random_shifts = [
            line.animate.shift(
                np.array([np.random.uniform(-2, 2), np.random.uniform(-2, 2), 0])
            ).rotate(np.random.uniform(-3, 3)).set_opacity(0)
            for line in grid_lines
        ]
        self.play(
            *random_shifts,
            FadeOut(grid_box),
            FadeOut(parallel_text),
            run_time=1.0
        )
        # 3. THE LOCKS (Approx 2s)
        # Create Padlocks for t2, t3, t4, t5
        locks = VGroup()
        for i in range(1, 5):
            # Simple geometric padlock
            body = Square(side_length=0.4, color=RED, fill_opacity=0.8, fill_color=RED_E)
            shackle = Arc(radius=0.15, start_angle=0, angle=PI, color=RED, stroke_width=4).next_to(body, UP, buff=0)
            lock = VGroup(body, shackle).move_to(vectors[i].get_center())
            locks.add(lock)
        # Pre-scale locks for visibility and safer FadeIn
        locks.scale(0.5)
        self.play(FadeIn(locks), run_time=0.5)
        self.wait(0.5)
        # 4. SEQUENTIAL PROCESSING ANIMATION (Approx 9s)
        # Pulse object (Using GREEN instead of GREEN_SCREEN for safety)
        pulse_dot = Dot(color=GREEN, radius=0.15).set_opacity(0)
        pulse_glow = Dot(color=GREEN, radius=0.4).set_opacity(0.3)
        pulse = VGroup(pulse_dot, pulse_glow)
        # Process t1
        self.play(
            vectors[0].animate.set_color(GREEN).set_fill(GREEN, opacity=0.3),
            run_time=0.5
        )
        # Loop through the sequence
        for i in range(4):
            # Get current arrow and next lock
            current_arrow = arrows[i]
            next_lock = locks[i] # locks[0] corresponds to vector[1]
            next_vector = vectors[i+1]
            # 1. Pulse travels along the arrow
            pulse.move_to(current_arrow.get_start())
            pulse.set_opacity(1)
            self.play(
                MoveAlongPath(pulse, current_arrow),
                run_time=1.0,
                rate_func=linear
            )
            # 2. Unlock/Smash the lock
            self.play(
                pulse.animate.set_opacity(0),
                next_lock.animate.scale(1.5).set_opacity(0), # Explode lock
                run_time=0.3
            )
            # 3. Activate next vector
            self.play(
                next_vector.animate.set_color(GREEN).set_fill(GREEN, opacity=0.3),
                run_time=0.4
            )
        # Final clean pause
        self.wait(2.0)
        
        # Dynamic Duration Hold
        # We wait for the specific audio duration passed by the engine
        self.wait(17.008)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
