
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
        # ---------------------------------------------------------
        # SETUP: Visual Elements
        # ---------------------------------------------------------
        # 1. Column Headers
        # Using Text for headers, arranged horizontally
        h_label = Text("Height", font_size=24, color=BLUE)
        w_label = Text("Weight", font_size=24, color=BLUE)
        a_label = Text("Age", font_size=24, color=BLUE)
        headers = VGroup(h_label, w_label, a_label)
        headers.arrange(RIGHT, buff=1.0)
        headers.to_edge(UP, buff=1.5)
        # 2. First Row Data (The single person)
        # Using Text for numbers
        r1_nums = ["175", "70", "25"]
        row1 = VGroup(*[Text(n, font_size=24, color=WHITE) for n in r1_nums])
        # Align row 1 numbers directly beneath headers
        for i, item in enumerate(row1):
            item.next_to(headers[i], DOWN, buff=0.5)
        # ---------------------------------------------------------
        # ANIMATION: Introduction
        # ---------------------------------------------------------
        # Narration: "Matrices are frequently used to hold datasets."
        self.play(
            FadeIn(headers, shift=DOWN),
            run_time=1.0
        )
        # Narration: "For example, if you have the height, weight, and age for one person..."
        self.play(
            Write(row1),
            run_time=1.0
        )
        self.wait(0.5)
        # ---------------------------------------------------------
        # SETUP: The Stack
        # ---------------------------------------------------------
        # Create additional rows to simulate "1000 people"
        # We will create a few visible rows, then dots, then a final row
        rows_data = [
            ["180", "82", "30"],
            ["165", "60", "22"],
            ["190", "95", "35"],
            ["155", "50", "19"]
        ]
        stack_group = VGroup(row1) # This will hold all rows inside the matrix
        new_rows_objs = []
        # Vertical spacing
        dy = 0.4
        # Create text objects for the subsequent rows
        for i, data_row in enumerate(rows_data):
            r_obj = VGroup(*[Text(n, font_size=24, color=WHITE) for n in data_row])
            # Align horizontally with headers/row1
            for j, item in enumerate(r_obj):
                # X position matches headers, Y position steps down
                target_y = row1[0].get_y() - (i + 1) * dy
                item.move_to([headers[j].get_x(), target_y, 0])
            new_rows_objs.append(r_obj)
            stack_group.add(r_obj)
        # Dots row
        dots_row = VGroup(*[Text("...", font_size=24, color=WHITE) for _ in range(3)])
        for j, item in enumerate(dots_row):
            target_y = row1[0].get_y() - (len(rows_data) + 1) * dy
            item.move_to([headers[j].get_x(), target_y, 0])
        stack_group.add(dots_row)
        # Final row (representing the 1000th entry)
        final_nums = ["172", "68", "28"]
        final_row = VGroup(*[Text(n, font_size=24, color=WHITE) for n in final_nums])
        for j, item in enumerate(final_row):
            target_y = row1[0].get_y() - (len(rows_data) + 2) * dy
            item.move_to([headers[j].get_x(), target_y, 0])
        stack_group.add(final_row)
        # ---------------------------------------------------------
        # ANIMATION: Stacking
        # ---------------------------------------------------------
        # Narration: "...you can stack these vectors..."
        # Animate the appearance of the rows rapidly to suggest stacking
        # We create a list of FadeIn animations with a lag
        anims = []
        for r in new_rows_objs:
            anims.append(FadeIn(r, shift=UP * 0.2))
        anims.append(FadeIn(dots_row, shift=UP * 0.2))
        anims.append(FadeIn(final_row, shift=UP * 0.2))
        self.play(
            LaggedStart(*anims, lag_ratio=0.15),
            run_time=3.0
        )
        # ---------------------------------------------------------
        # ANIMATION: Solidify / Brackets
        # ---------------------------------------------------------
        # Create brackets manually using Lines (No LaTeX/Matrix Mobject)
        # Calculate bounds of the stack
        top_y = row1.get_top()[1] + 0.1
        bottom_y = final_row.get_bottom()[1] - 0.1
        left_x = row1.get_left()[0] - 0.3
        right_x = row1.get_right()[0] + 0.3
        bracket_width = 0.15
        # Left Bracket
        lb_line = Line([left_x, top_y, 0], [left_x, bottom_y, 0], color=WHITE)
        lb_top = Line([left_x, top_y, 0], [left_x + bracket_width, top_y, 0], color=WHITE)
        lb_bot = Line([left_x, bottom_y, 0], [left_x + bracket_width, bottom_y, 0], color=WHITE)
        l_bracket = VGroup(lb_line, lb_top, lb_bot)
        # Right Bracket
        rb_line = Line([right_x, top_y, 0], [right_x, bottom_y, 0], color=WHITE)
        rb_top = Line([right_x, top_y, 0], [right_x - bracket_width, top_y, 0], color=WHITE)
        rb_bot = Line([right_x, bottom_y, 0], [right_x - bracket_width, bottom_y, 0], color=WHITE)
        r_bracket = VGroup(rb_line, rb_top, rb_bot)
        # Narration: "...to form a single one-thousand-by-three matrix."
        self.play(
            Create(l_bracket),
            Create(r_bracket),
            run_time=1.5
        )
        # ---------------------------------------------------------
        # ANIMATION: Dimensions Label
        # ---------------------------------------------------------
        # Label: "1000 x 3"
        dim_text = Text("1000 x 3", font_size=32, color=YELLOW)
        dim_text.next_to(r_bracket, RIGHT, buff=0.5)
        self.play(
            Write(dim_text),
            run_time=1.5
        )
        # Hold for remaining time
        self.wait(4.0)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 12.524
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
