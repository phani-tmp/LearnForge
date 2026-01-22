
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
        # 1. Setup Data and Objects
        # Colors
        NUMBER_COLOR = BLUE
        SYNTAX_COLOR = GREY_A
        LABEL_COLOR = YELLOW
        # Helper to create row components
        def create_row_components(start_val):
            lb = Text("[", color=SYNTAX_COLOR)
            rb = Text("]", color=SYNTAX_COLOR)
            c1 = Text(",", color=SYNTAX_COLOR)
            c2 = Text(",", color=SYNTAX_COLOR)
            n1 = Text(str(start_val), color=NUMBER_COLOR)
            n2 = Text(str(start_val + 1), color=NUMBER_COLOR)
            n3 = Text(str(start_val + 2), color=NUMBER_COLOR)
            # Group for list arrangement: [ 1 , 2 , 3 ]
            # Note: We keep them separate to animate positions, but return a group for initial layout
            return VGroup(lb, n1, c1, n2, c2, n3, rb)
        # Create 3 rows
        row1_group = create_row_components(1)
        row2_group = create_row_components(4)
        row3_group = create_row_components(7)
        # Outer syntax
        outer_lb = Text("[", color=SYNTAX_COLOR)
        outer_rb = Text("]", color=SYNTAX_COLOR)
        outer_c1 = Text(",", color=SYNTAX_COLOR)
        outer_c2 = Text(",", color=SYNTAX_COLOR)
        # 2. Initial State: List of Lists [[...], [...], [...]]
        # Assemble the full list structure
        full_list = VGroup(
            outer_lb,
            row1_group,
            outer_c1,
            row2_group,
            outer_c2,
            row3_group,
            outer_rb
        ).arrange(RIGHT, buff=0.15)
        full_list.move_to(ORIGIN)
        # 3. Animation Sequence
        # Narration: "A matrix is essentially a two-dimensional collection of numbers."
        self.play(Write(full_list), run_time=2)
        self.wait(0.5)
        # Narration: "We represent this structure as a list of lists..."
        # Highlight the rows to show they are lists
        self.play(
            row1_group.animate.set_color(GREEN),
            row2_group.animate.set_color(GREEN),
            row3_group.animate.set_color(GREEN),
            run_time=1
        )
        self.play(
            row1_group.animate.set_color(WHITE),
            row2_group.animate.set_color(WHITE),
            row3_group.animate.set_color(WHITE),
            # Restore numbers to BLUE manually since set_color(WHITE) overrides everything
            row1_group[1].animate.set_color(NUMBER_COLOR),
            row1_group[3].animate.set_color(NUMBER_COLOR),
            row1_group[5].animate.set_color(NUMBER_COLOR),
            row2_group[1].animate.set_color(NUMBER_COLOR),
            row2_group[3].animate.set_color(NUMBER_COLOR),
            row2_group[5].animate.set_color(NUMBER_COLOR),
            row3_group[1].animate.set_color(NUMBER_COLOR),
            row3_group[3].animate.set_color(NUMBER_COLOR),
            row3_group[5].animate.set_color(NUMBER_COLOR),
            run_time=0.5
        )
        # Narration: "...where each inner list acts as a row..."
        # Transition 1: Break the line into a vertical stack of lists
        # Target positions for the rows
        row_height = 0.8
        # Define target groups for the stack phase (keeping syntax)
        stack_group = VGroup(row1_group, row2_group, row3_group).arrange(DOWN, buff=0.5)
        self.play(
            FadeOut(outer_lb), FadeOut(outer_rb), FadeOut(outer_c1), FadeOut(outer_c2),
            Transform(row1_group, stack_group[0]),
            Transform(row2_group, stack_group[1]),
            Transform(row3_group, stack_group[2]),
            run_time=2
        )
        # Narration: "...creating a rectangular grid of size n by k."
        # Transition 2: Transform lists into grid (remove brackets/commas, align numbers)
        # Extract numbers and syntax from current row groups
        # Indices in row_group: 0:[, 1:n1, 2:,, 3:n2, 4:,, 5:n3, 6:]
        r1_nums = VGroup(row1_group[1], row1_group[3], row1_group[5])
        r2_nums = VGroup(row2_group[1], row2_group[3], row2_group[5])
        r3_nums = VGroup(row3_group[1], row3_group[3], row3_group[5])
        all_nums = VGroup(r1_nums, r2_nums, r3_nums)
        # Items to fade out
        junk = VGroup(
            row1_group[0], row1_group[2], row1_group[4], row1_group[6],
            row2_group[0], row2_group[2], row2_group[4], row2_group[6],
            row3_group[0], row3_group[2], row3_group[4], row3_group[6]
        )
        # Define grid target
        grid_target = all_nums.copy()
        grid_target.arrange_in_grid(rows=3, cols=3, buff=0.8)
        grid_target.move_to(ORIGIN)
        # Matrix Brackets
        # We manually create brackets to fit the grid
        matrix_height = grid_target.height + 0.5
        matrix_width = grid_target.width + 0.5
        left_bracket = Text("[", font_size=100, color=WHITE).scale_to_fit_height(matrix_height)
        right_bracket = Text("]", font_size=100, color=WHITE).scale_to_fit_height(matrix_height)
        left_bracket.next_to(grid_target, LEFT, buff=0.2)
        right_bracket.next_to(grid_target, RIGHT, buff=0.2)
        matrix_brackets = VGroup(left_bracket, right_bracket)
        # Animate to Grid
        self.play(
            FadeOut(junk),
            Transform(all_nums, grid_target),
            FadeIn(matrix_brackets),
            run_time=2.5
        )
        # Labels: n rows, k columns
        # n rows (height)
        row_line = Line(
            start=left_bracket.get_top() + LEFT * 0.5,
            end=left_bracket.get_bottom() + LEFT * 0.5,
            color=LABEL_COLOR
        )
        # Add ticks to line
        rtick_top = Line(row_line.get_start() + RIGHT*0.1, row_line.get_start() + LEFT*0.1, color=LABEL_COLOR)
        rtick_bot = Line(row_line.get_end() + RIGHT*0.1, row_line.get_end() + LEFT*0.1, color=LABEL_COLOR)
        row_indicator = VGroup(row_line, rtick_top, rtick_bot)
        row_label = Text("n rows", color=LABEL_COLOR, font_size=24)
        row_label.next_to(row_line, LEFT)
        # k columns (width)
        col_line = Line(
            start=left_bracket.get_top() + UP * 0.5,
            end=right_bracket.get_top() + UP * 0.5,
            color=LABEL_COLOR
        )
        ctick_left = Line(col_line.get_start() + UP*0.1, col_line.get_start() + DOWN*0.1, color=LABEL_COLOR)
        ctick_right = Line(col_line.get_end() + UP*0.1, col_line.get_end() + DOWN*0.1, color=LABEL_COLOR)
        col_indicator = VGroup(col_line, ctick_left, ctick_right)
        col_label = Text("k columns", color=LABEL_COLOR, font_size=24)
        col_label.next_to(col_line, UP)
        self.play(
            Create(row_indicator),
            Write(row_label),
            Create(col_indicator),
            Write(col_label),
            run_time=2
        )
        self.wait(2.2)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 12.692
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
