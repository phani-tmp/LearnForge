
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
        # Background: Abstract "Database" / "Library" Grid
        # Create a grid of rectangles representing data slots
        database_grid = VGroup()
        for r in range(6):
            for c in range(10):
                slot = Rectangle(width=1.0, height=0.5, stroke_width=1, color=GREY)
                slot.move_to(np.array([c - 4.5, r - 2.5, 0]))
                database_grid.add(slot)
        database_grid.set_opacity(0.3)
        self.play(FadeIn(database_grid), run_time=2.0)
        # Narration: "To understand the mechanics of Attention, imagine a retrieval system..."
        # The Input Vector (Represented as a data packet/column)
        # Using a VGroup of small squares to imply a vector of numbers
        vec_squares = VGroup(*[Square(side_length=0.5, fill_opacity=0.8, color=WHITE) for _ in range(4)])
        vec_squares.arrange(DOWN, buff=0)
        vec_label = Text("Input", font_size=24, color=WHITE).next_to(vec_squares, UP, buff=0.2)
        input_vector = VGroup(vec_squares, vec_label)
        input_vector.move_to(ORIGIN)
        self.play(Create(input_vector), run_time=1.5)
        self.wait(1.0)
        # Narration: "...like a file cabinet or a database search."
        # Move input to the left to make room for the split
        self.play(input_vector.animate.to_edge(LEFT, buff=1.5), run_time=1.5)
        # Narration: "The Transformer splits every input vector..."
        # Create the three roles: Query, Key, Value
        # We represent them as colored vectors derived from the input
        # 1. Query (Yellow)
        q_squares = vec_squares.copy().set_color(YELLOW)
        q_label = Text("Query", font_size=24, color=YELLOW).next_to(q_squares, UP, buff=0.2)
        q_group = VGroup(q_squares, q_label)
        # 2. Key (Blue)
        k_squares = vec_squares.copy().set_color(BLUE)
        k_label = Text("Key", font_size=24, color=BLUE).next_to(k_squares, UP, buff=0.2)
        k_group = VGroup(k_squares, k_label)
        # 3. Value (Green)
        v_squares = vec_squares.copy().set_color(GREEN)
        v_label = Text("Value", font_size=24, color=GREEN).next_to(v_squares, UP, buff=0.2)
        v_group = VGroup(v_squares, v_label)
        # Initial position for transformation (at the input vector)
        q_group.move_to(input_vector[0].get_center())
        k_group.move_to(input_vector[0].get_center())
        v_group.move_to(input_vector[0].get_center())
        # Narration: "...into three distinct roles: Query, Key, and Value."
        # Animate the split (Expansion)
        # Target positions
        q_target = q_group.copy().move_to(RIGHT * 2 + UP * 2)
        k_target = k_group.copy().move_to(RIGHT * 2)
        v_target = v_group.copy().move_to(RIGHT * 2 + DOWN * 2)
        # Arrows connecting Input to Q, K, V
        arrow_q = Arrow(input_vector[0].get_right(), q_target[0].get_left(), color=YELLOW, buff=0.1)
        arrow_k = Arrow(input_vector[0].get_right(), k_target[0].get_left(), color=BLUE, buff=0.1)
        arrow_v = Arrow(input_vector[0].get_right(), v_target[0].get_left(), color=GREEN, buff=0.1)
        # Perform the split animation
        self.play(
            TransformFromCopy(input_vector[0], q_group),
            TransformFromCopy(input_vector[0], k_group),
            TransformFromCopy(input_vector[0], v_group),
            run_time=1.0
        )
        self.play(
            q_group.animate.move_to(q_target.get_center()),
            k_group.animate.move_to(k_target.get_center()),
            v_group.animate.move_to(v_target.get_center()),
            Create(arrow_q),
            Create(arrow_k),
            Create(arrow_v),
            run_time=2.0
        )
        # Emphasize the labels
        self.play(
            Write(q_group[1]), # Label Q
            Write(k_group[1]), # Label K
            Write(v_group[1]), # Label V
            run_time=2.0
        )
        # Final hold to sync with narration and allow reading
        self.wait(2.82)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 13.82
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
