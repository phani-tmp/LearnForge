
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
try:
    from manim_chemistry import *
except ImportError:
    pass

class MyScene(MovingCameraScene):
    def construct(self):
        # NO HEADER - Handled by UI
        
        # Main Content
        # Create the input column data
        input_header_text = Text("Infection_Type", font_size=24, color=BLUE)
        input_header_box = Rectangle(width=3.5, height=0.8, color=BLUE, fill_opacity=0.2, fill_color=BLUE)
        input_header = VGroup(input_header_box, input_header_text)
        # Data rows
        row_labels = ["Sepsis", "Wound", "None", "Sepsis"]
        input_rows = VGroup()
        for i, label in enumerate(row_labels):
            box = Rectangle(width=3.5, height=0.8, color=WHITE)
            txt = Text(label, font_size=24)
            row = VGroup(box, txt)
            input_rows.add(row)
        # Arrange input column
        input_group = VGroup(input_header, *input_rows).arrange(DOWN, buff=0)
        input_group.move_to(ORIGIN)
        # 1. Intro: Show the raw data
        self.play(FadeIn(input_group), run_time=1.5)
        self.wait(0.5)
        # 2. Move input to the left to make space
        self.play(input_group.animate.to_edge(LEFT, buff=1), run_time=1.0)
        # Create Output Headers (One-Hot Encoded)
        out_labels = ["Is_Sepsis", "Is_Wound", "Is_None"]
        output_headers = VGroup()
        for label in out_labels:
            box = Rectangle(width=2.5, height=0.8, color=TEAL, fill_opacity=0.2, fill_color=TEAL)
            txt = Text(label, font_size=20, color=TEAL)
            header = VGroup(box, txt)
            output_headers.add(header)
        output_headers.arrange(RIGHT, buff=0.2)
        output_headers.next_to(input_group, RIGHT, buff=1.5, aligned_edge=UP)
        # Arrows indicating expansion
        split_arrow = Arrow(
            start=input_header.get_right(),
            end=output_headers.get_left(),
            color=GREY
        )
        expansion_text = Text("One-Hot Encoding", font_size=20, color=GREY).next_to(split_arrow, UP, buff=0.1)
        self.play(
            FadeIn(output_headers),
            GrowArrow(split_arrow),
            Write(expansion_text),
            run_time=1.5
        )
        # 3. Populate the binary columns
        # Logic: Sepsis -> 1 0 0, Wound -> 0 1 0, None -> 0 0 1
        data_map = {
            "Sepsis": [1, 0, 0],
            "Wound":  [0, 1, 0],
            "None":   [0, 0, 1]
        }
        grid_rows = VGroup()
        # Iterate through input rows to generate output cells
        for i, row_obj in enumerate(input_rows):
            label_text = row_labels[i]
            bits = data_map[label_text]
            current_row_cells = VGroup()
            for j, bit in enumerate(bits):
                # Determine color: Green for 1, Grey for 0
                num_color = GREEN if bit == 1 else GREY_B
                weight = "BOLD" if bit == 1 else "NORMAL"
                # Cell background
                cell_box = Rectangle(width=2.5, height=0.8, color=GREY, stroke_width=1)
                # Cell number
                cell_num = Text(str(bit), font_size=24, color=num_color, weight=weight)
                cell = VGroup(cell_box, cell_num)
                # Position relative to the specific header
                cell.move_to(output_headers[j].get_center())
                # Shift down based on row index (taking into account header height)
                cell.shift(DOWN * (0.8 * (i + 1)))
                current_row_cells.add(cell)
            grid_rows.add(current_row_cells)
        # Animation: Process row by row
        for i in range(len(row_labels)):
            # Highlight input row
            input_rows[i][0].set_stroke(YELLOW, width=4) # Highlight box
            # Create the row of 1s and 0s
            self.play(
                FadeIn(grid_rows[i], shift=RIGHT),
                run_time=0.8
            )
            # Un-highlight input
            input_rows[i][0].set_stroke(WHITE, width=2)
        # 4. Final visual cue: Highlight the diagonal/pattern of "1"s to show distinct categories
        ones_group = VGroup()
        for r_idx, label in enumerate(row_labels):
            bits = data_map[label]
            col_idx = bits.index(1)
            # Extract the text object of the '1' from the nested VGroup structure
            # grid_rows[row][col][1] is the Text object
            ones_group.add(grid_rows[r_idx][col_idx][1])
        self.play(
            ones_group.animate.scale(1.5).set_color(YELLOW),
            run_time=1.0
        )
        self.play(
            ones_group.animate.scale(1/1.5).set_color(GREEN),
            run_time=1.0
        )
        # Hold for remaining duration to match ~15.26s
        self.wait(2)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 15.26
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
