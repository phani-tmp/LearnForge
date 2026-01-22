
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
        # Scene: The Mechanism of Sinusoidal Positional Encodings - Part 4
        # Focus: Visualizing the PE heatmap, frequency differences, and the unique position vector.
        # Configuration for the heatmap
        ROWS = 30
        COLS = 20
        RECT_H = 0.18
        RECT_W = 0.3
        BASE_FREQ = 0.8
        # Create the heatmap VGroup
        heatmap = VGroup()
        for r in range(ROWS):
            row_group = VGroup()
            for c in range(COLS):
                # Calculate frequency: higher dimensions (c) have lower frequency (longer wavelength)
                # Using exponential decay to simulate the 10000^(2i/d_model) term
                divisor = 1.25 ** c
                freq = BASE_FREQ / divisor
                # Calculate sinusoidal value based on position (r)
                val = math.sin(r * freq)
                # Map value (-1 to 1) to Color (Blue to Yellow)
                alpha = (val + 1) / 2
                color = interpolate_color(BLUE, YELLOW, alpha)
                # Create the grid cell
                rect = Rectangle(width=RECT_W, height=RECT_H)
                rect.set_stroke(width=0)
                rect.set_fill(color, opacity=1)
                # Position the cell
                rect.move_to(RIGHT * c * RECT_W + DOWN * r * RECT_H)
                row_group.add(rect)
            heatmap.add(row_group)
        # Center the heatmap on screen
        heatmap.center()
        # Create Labels
        pos_label = Text("Position", font_size=24).rotate(90 * DEGREES)
        pos_label.next_to(heatmap, LEFT, buff=0.3)
        dim_label = Text("Dimension (Wavelength)", font_size=24)
        dim_label.next_to(heatmap, UP, buff=0.3)
        # --- Animation Sequence (Total ~16s) ---
        # 1. Intro: Reveal the Heatmap (2.5s)
        self.play(
            FadeIn(heatmap, shift=UP),
            Write(pos_label),
            Write(dim_label),
            run_time=2
        )
        self.wait(0.5)
        # 2. Left Side: High Frequency / Rapid Oscillation (3.5s)
        # Focus on the first column (Dimension 0)
        left_col = VGroup(*[heatmap[r][0] for r in range(ROWS)])
        left_rect = SurroundingRectangle(left_col, color=WHITE, buff=0.05)
        left_text = Text("Rapid Oscillation", font_size=20, color=WHITE).next_to(left_rect, DOWN)
        self.play(Create(left_rect), FadeIn(left_text), run_time=0.5)
        # Animate a tracer moving down to emphasize the rapid changes
        tracer_left = Dot(color=RED, radius=0.08).move_to(left_col[0].get_center())
        self.play(
            MoveAlongPath(tracer_left, Line(left_col[0].get_center(), left_col[-1].get_center())),
            run_time=2,
            rate_func=linear
        )
        self.play(FadeOut(tracer_left), FadeOut(left_rect), FadeOut(left_text), run_time=0.5)
        # 3. Right Side: Low Frequency / Slow Change (3.5s)
        # Focus on the last column (High Dimension)
        right_col = VGroup(*[heatmap[r][-1] for r in range(ROWS)])
        right_rect = SurroundingRectangle(right_col, color=WHITE, buff=0.05)
        right_text = Text("Slow Change", font_size=20, color=WHITE).next_to(right_rect, DOWN)
        self.play(Create(right_rect), FadeIn(right_text), run_time=0.5)
        # Animate a tracer moving down to emphasize stability/slow gradient
        tracer_right = Dot(color=RED, radius=0.08).move_to(right_col[0].get_center())
        self.play(
            MoveAlongPath(tracer_right, Line(right_col[0].get_center(), right_col[-1].get_center())),
            run_time=2,
            rate_func=linear
        )
        self.play(FadeOut(tracer_right), FadeOut(right_rect), FadeOut(right_text), run_time=0.5)
        # 4. Fingerprint: Unique Vector for a Position (6.1s)
        # Highlight a specific row (e.g., row 12)
        target_row_idx = 12
        target_row = heatmap[target_row_idx]
        row_rect = SurroundingRectangle(target_row, color=RED, buff=0.05)
        fingerprint_text = Text("Unique Fingerprint", font_size=24, color=RED)
        fingerprint_text.next_to(row_rect, RIGHT)
        self.play(Create(row_rect), Write(fingerprint_text), run_time=1)
        # Extract and display the row as a distinct vector
        row_clone = target_row.copy()
        self.play(
            row_clone.animate.scale(1.2).next_to(heatmap, DOWN, buff=1.0),
            run_time=2
        )
        # Hold final frame to allow narration to finish
        self.wait(3.1)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 16.1
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
