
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
        # Define column widths and row height
        col_widths = [1.5, 1.5, 2.5, 3.5, 4.0]
        row_height = 0.8
        start_x = -6.0
        start_y = 2.5
        # Define data content
        headers = ["ID", "Age", "Gender", "Infection_Type", "Comorbidities"]
        data_rows = [
            ["001", "45", "Male", "Bacterial", "None"],
            ["002", "62", "Female", "Viral", "Hypertension"],
            ["003", "30", "Male", "Fungal", "Asthma"],
        ]
        # Create VGroups to hold different parts of the table
        all_cells = VGroup()
        header_group = VGroup()
        numeric_columns = VGroup()     # ID and Age
        categorical_columns = VGroup() # Gender, Infection, Comorbidities
        text_group = VGroup()
        # Helper to build the grid
        current_y = start_y
        # 1. Build Header Row
        current_x = start_x
        for i, title in enumerate(headers):
            # Create cell rectangle
            rect = Rectangle(width=col_widths[i], height=row_height, color=BLUE)
            rect.move_to([current_x + col_widths[i]/2, current_y, 0])
            # Create text
            txt = Text(title, font_size=20, color=BLUE_A)
            txt.move_to(rect.get_center())
            # Add to groups
            cell_group = VGroup(rect, txt)
            header_group.add(cell_group)
            all_cells.add(cell_group)
            # Categorize columns
            if i < 2:
                numeric_columns.add(cell_group)
            else:
                categorical_columns.add(cell_group)
            current_x += col_widths[i]
        # 2. Build Data Rows
        for row_idx, row_data in enumerate(data_rows):
            current_y -= row_height
            current_x = start_x
            for i, content in enumerate(row_data):
                # Create cell rectangle
                rect = Rectangle(width=col_widths[i], height=row_height, color=GREY)
                rect.move_to([current_x + col_widths[i]/2, current_y, 0])
                # Create text
                txt = Text(content, font_size=24, color=WHITE)
                txt.move_to(rect.get_center())
                # Add to groups
                cell_group = VGroup(rect, txt)
                all_cells.add(cell_group)
                text_group.add(txt)
                # Categorize columns
                if i < 2:
                    numeric_columns.add(cell_group)
                else:
                    categorical_columns.add(cell_group)
                current_x += col_widths[i]
        # Center the whole table
        all_cells.move_to(ORIGIN)
        # ANIMATION SEQUENCE (Total ~12.5s)
        # 1. Appear (2s)
        self.play(FadeIn(all_cells, shift=UP), run_time=1.5)
        self.wait(0.5)
        # 2. Dim Numeric Columns (ID, Age) to emphasize isolation (2s)
        # "We begin by isolating the categorical variables within the dataset."
        self.play(
            numeric_columns.animate.set_opacity(0.2),
            run_time=2
        )
        # 3. Highlight Categorical Headers (2s)
        # "These are non-numeric features..."
        cat_headers = VGroup(*[categorical_columns[i] for i in range(3)]) # Top 3 cells of categorical group
        self.play(
            categorical_columns.animate.set_color(YELLOW),
            run_time=2
        )
        # 4. Zoom/Focus effect (3s)
        # Scale up the table and shift so categorical columns are central
        # "such as patient gender, specific infection types..."
        scale_factor = 1.3
        shift_vector = LEFT * 2.5 # Shift left to bring right side to center
        self.play(
            all_cells.animate.scale(scale_factor).shift(shift_vector),
            run_time=2.5
        )
        # 5. Glow text for specific examples (3s)
        # "...or the presence of comorbidities like hypertension."
        # Extracting text objects from the categorical columns for glowing effect
        target_texts = VGroup()
        for group in categorical_columns:
            # Assuming group[1] is the text object based on construction order
            target_texts.add(group[1])
        self.play(
            target_texts.animate.set_color(PURE_RED).scale(1.1),
            rate_func=there_and_back,
            run_time=2.5
        )
        self.wait(0.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 12.548
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
