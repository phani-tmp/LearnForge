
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
        # Setup the matrix data manually to avoid LaTeX
        matrix_values = [
            ["1", "5", "2"],
            ["4", "0", "8"],
            ["3", "7", "9"]
        ]
        # Create the grid of numbers using Text objects
        rows_group = VGroup()
        for row_list in matrix_values:
            row_vgroup = VGroup()
            for val in row_list:
                # Create text for each number
                num = Text(val, font_size=40)
                row_vgroup.add(num)
            # Arrange numbers in the row
            row_vgroup.arrange(RIGHT, buff=0.8)
            rows_group.add(row_vgroup)
        # Arrange the rows vertically
        rows_group.arrange(DOWN, buff=0.6)
        # Create Brackets using Text, scaled to fit the grid
        left_bracket = Text("[", font_size=120)
        left_bracket.scale_to_fit_height(rows_group.height + 0.4)
        left_bracket.next_to(rows_group, LEFT, buff=0.2)
        right_bracket = Text("]", font_size=120)
        right_bracket.scale_to_fit_height(rows_group.height + 0.4)
        right_bracket.next_to(rows_group, RIGHT, buff=0.2)
        # Group the matrix components
        matrix_obj = VGroup(left_bracket, rows_group, right_bracket)
        matrix_obj.move_to(ORIGIN).shift(RIGHT * 0.5)
        # Create the Label 'A'
        label_a = Text("A", font_size=60, color=BLUE)
        equals_sign = Text("=", font_size=60)
        label_group = VGroup(label_a, equals_sign).arrange(RIGHT, buff=0.3)
        label_group.next_to(matrix_obj, LEFT, buff=0.5)
        # ---------------------------------------------------------
        # Animation 1: Intro (Show A = Matrix)
        # Narration: "We typically use capital letters to denote matrices."
        # ---------------------------------------------------------
        self.play(
            Write(label_group),
            FadeIn(matrix_obj),
            run_time=1.5
        )
        self.wait(1)
        # ---------------------------------------------------------
        # Animation 2: Row 0 Highlight
        # Narration: "Because we use zero-based indexing, the top-left element is always at row zero..."
        # ---------------------------------------------------------
        # Define Row 0 (first row in rows_group)
        row_0_group = rows_group[0]
        row_rect = SurroundingRectangle(row_0_group, color=YELLOW, buff=0.15)
        row_label = Text("Row 0", font_size=24, color=YELLOW)
        row_label.next_to(row_rect, RIGHT, buff=0.2)
        self.play(
            Create(row_rect),
            Write(row_label),
            run_time=1.0
        )
        self.wait(2.5)
        # ---------------------------------------------------------
        # Animation 3: Column 0 Highlight
        # Narration: "...column zero,"
        # ---------------------------------------------------------
        # Define Col 0 (first element of each row)
        col_0_elements = VGroup(rows_group[0][0], rows_group[1][0], rows_group[2][0])
        col_rect = SurroundingRectangle(col_0_elements, color=GREEN, buff=0.15)
        col_label = Text("Column 0", font_size=24, color=GREEN)
        col_label.next_to(col_rect, DOWN, buff=0.2)
        # Transform from Row highlight to Column highlight
        self.play(
            ReplacementTransform(row_rect, col_rect),
            ReplacementTransform(row_label, col_label),
            run_time=1.0
        )
        self.wait(2.0)
        # ---------------------------------------------------------
        # Animation 4: Element [0][0] Focus
        # Narration: "...rather than row one."
        # ---------------------------------------------------------
        # Define Element [0][0] (top-left)
        elem_00 = rows_group[0][0]
        elem_rect = SurroundingRectangle(elem_00, color=RED, buff=0.15)
        elem_label = Text("Index [0][0]", font_size=24, color=RED)
        # Position label slightly above and left to avoid crowding
        elem_label.next_to(elem_rect, UP, buff=0.3).shift(LEFT * 0.2)
        self.play(
            ReplacementTransform(col_rect, elem_rect),
            ReplacementTransform(col_label, elem_label),
            run_time=1.0
        )
        self.wait(1.54)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 11.54
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
