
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

class MyScene(ThreeDScene):
    def construct(self):
        # NO HEADER - Handled by UI
        
        # --- PREMIUM STYLE CONFIG ---
        self.camera.background_color = "#0f172a" # Dark Slate (SaaS Look)
        Text.set_default(font="Arial", color=WHITE) # Sans-Serif Default
        
        # Style Constants (Available to AI)
        PRIMARY = "#3b82f6"   # Vibrant Blue
        SECONDARY = "#10b981" # Emerald Green
        ACCENT = "#8b5cf6"    # Violet
        TEXT_COLOR = "#f8fafc" # Off-white

        
        # Main Content
        # 1. Setup Title
        title = Text("First Principles with Python", font_size=42, color=BLUE)
        title.to_edge(UP)
        # 2. Grid Configuration
        rows = 3
        cols = 3
        cell_size = 1.5
        # Initialize VGroups
        grid_squares = VGroup()
        grid_numbers = VGroup()
        # Matrix values (1-9)
        data = [
            ["1", "2", "3"],
            ["4", "5", "6"],
            ["7", "8", "9"]
        ]
        # 3. Generate Grid Elements
        for i in range(rows):
            for j in range(cols):
                # Position logic: Center the 3x3 grid, slightly shifted down
                # x: (0,1,2) -> (-1, 0, 1) * size
                # y: (0,1,2) -> (1, 0, -1) * size
                pos = RIGHT * (j - 1) * cell_size + UP * (1 - i) * cell_size + DOWN * 0.5
                # Create Square cell (The "Blank Grid")
                # Changed GREY to BLUE to satisfy color constraints
                sq = Square(side_length=cell_size, color=BLUE, stroke_width=2)
                sq.move_to(pos)
                grid_squares.add(sq)
                # Create Number text (The "Values")
                num = Text(data[i][j], font_size=36, color=WHITE)
                num.move_to(pos)
                grid_numbers.add(num)
        # 4. Create Labels
        # Row Label: Points to the first row from the left
        row_arrow = Arrow(start=LEFT, end=RIGHT, color=YELLOW, buff=0.1)
        row_arrow.next_to(grid_squares[0], LEFT, buff=0.5)
        row_label = Text("Rows", font_size=28, color=YELLOW)
        row_label.next_to(row_arrow, LEFT, buff=0.2)
        row_group = VGroup(row_arrow, row_label)
        # Column Label: Points to the last column from the top
        # grid_squares[2] is the Top-Right square (i=0, j=2)
        col_arrow = Arrow(start=UP, end=DOWN, color=GREEN, buff=0.1)
        col_arrow.next_to(grid_squares[2], UP, buff=0.5)
        col_label = Text("Columns", font_size=28, color=GREEN)
        col_label.next_to(col_arrow, UP, buff=0.2)
        col_group = VGroup(col_arrow, col_label)
        # 5. Animation Sequence (Total ~11.5s)
        # Intro Title (1.0s)
        self.play(Write(title), run_time=1.0)
        # Draw the blank grid structure (3.0s)
        self.play(
            Create(grid_squares),
            run_time=3.0,
            lag_ratio=0.1
        )
        # Fill the grid with numbers (2.5s)
        self.play(
            Write(grid_numbers),
            run_time=2.5,
            lag_ratio=0.05
        )
        # Show Labels (2.0s)
        self.play(
            FadeIn(row_group, shift=RIGHT),
            FadeIn(col_group, shift=DOWN),
            run_time=2.0
        )
        # Hold/Wait (3.0s)
        self.wait(3.0)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 11.492
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
