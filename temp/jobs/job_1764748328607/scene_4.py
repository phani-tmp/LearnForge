
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("SLO 4: Input Processing: Token", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Setup basic visual elements
        # Colors
        c_token = BLUE_B
        c_matrix = TEAL_E
        c_highlight = YELLOW
        c_vector = GREEN
        # 1. Create the Token Column (Left side)
        token_words = ["cat", "run", "king", "eat", "sky"]
        tokens = VGroup()
        for word in token_words:
            t = Text(word, font_size=36, color=WHITE)
            tokens.add(t)
        tokens.arrange(DOWN, buff=0.6)
        tokens.to_edge(LEFT, buff=1.0)
        # Create a box around the tokens to represent the input sequence
        token_box = Rectangle(width=2.5, height=tokens.height + 0.5, color=GREY)
        token_box.move_to(tokens.center())
        # 2. Create the Lookup Matrix (Center)
        # We visualize a schematic V x d_model matrix
        matrix_frame = Rectangle(height=6, width=4, color=WHITE)
        matrix_frame.next_to(token_box, RIGHT, buff=1.5)
        # Fill matrix with "data" rows (schematic lines)
        matrix_rows = VGroup()
        target_row_index = 2 # Corresponding to "king"
        target_row_rect = None
        for i in range(len(token_words)):
            # Create a visual row
            row = VGroup()
            # Create small cells to imply dimension d_model
            for j in range(8): 
                cell = Square(side_length=0.3, fill_opacity=0.4, fill_color=c_matrix, stroke_width=1, stroke_color=c_matrix)
                row.add(cell)
            row.arrange(RIGHT, buff=0)
            # Position row aligned with the corresponding token
            row.move_to(matrix_frame.get_center())
            y_pos = tokens[i].get_center()[1]
            row.set_y(y_pos)
            if i == target_row_index:
                target_row_rect = row
                target_row_rect.set_color(c_highlight) # Pre-color the target for later logic
                for cell in target_row_rect:
                    cell.set_fill(c_highlight, opacity=0.2)
            matrix_rows.add(row)
        # Labels
        matrix_label = Text("Embedding Matrix", font_size=24, color=c_matrix).next_to(matrix_frame, UP)
        dim_label = Text("d_model = 512", font_size=20, color=GREY).next_to(matrix_frame, DOWN)
        # 3. ANIMATION START (0s)
        self.play(
            Write(tokens),
            Create(token_box),
            Create(matrix_frame),
            Create(matrix_rows),
            Write(matrix_label),
            Write(dim_label),
            run_time=3
        )
        # 4. Selection Action (3s - 7s)
        # Highlight "king"
        target_token = tokens[target_row_index]
        selection_box = Rectangle(width=2.0, height=0.6, color=c_highlight)
        selection_box.move_to(target_token.get_center())
        self.play(
            Create(selection_box),
            target_token.animate.set_color(c_highlight),
            run_time=1
        )
        # Highlight corresponding row
        self.play(
            target_row_rect.animate.set_stroke(c_highlight, width=3).set_fill(opacity=0.8),
            run_time=1
        )
        # Extract the row
        extracted_vector = target_row_rect.copy()
        self.play(
            extracted_vector.animate.scale(1.2).move_to(RIGHT * 4),
            run_time=1.5
        )
        # 5. Transformation to Numbers (7s - 11s)
        # Create text representation of the vector
        vector_text_str = "[ 0.12,  -0.94,  0.05,  ...,  0.88 ]"
        vector_values = Text(vector_text_str, font_size=32, color=c_vector)
        vector_values.move_to(extracted_vector.get_center())
        self.play(
            ReplacementTransform(extracted_vector, vector_values),
            run_time=1
        )
        # Label the extracted vector
        vector_label = Text("Float Vector", font_size=24, color=WHITE).next_to(vector_values, UP)
        self.play(Write(vector_label), run_time=1)
        self.wait(1)
        # 6. 3D Space Transformation (11s - 20s)
        # Clear the 2D setup to make room for 3D
        group_2d = VGroup(
            tokens, token_box, matrix_frame, matrix_rows, 
            matrix_label, dim_label, selection_box, target_token
        )
        self.play(
            FadeOut(group_2d),
            vector_values.animate.to_corner(UL),
            vector_label.animate.next_to(vector_values, UP, aligned_edge=LEFT).to_corner(UL).shift(DOWN*0.5),
            run_time=1.5
        )
        # Setup 3D Axes
        axes = ThreeDAxes(
            x_range=[-2, 2], y_range=[-2, 2], z_range=[-2, 2],
            x_length=5, y_length=5, z_length=5
        )
        axes_labels = axes.get_axis_labels(
            Text("x").scale(0.5), Text("y").scale(0.5), Text("z").scale(0.5)
        )
        space_group = VGroup(axes, axes_labels)
        space_group.shift(DOWN * 0.5 + RIGHT * 1) # Center roughly
        # Create the vector arrow
        # Direction based on arbitrary "King" semantics
        arrow_end = np.array([1.5, 1.0, 1.2]) 
        vector_arrow = Arrow3D(
            start=axes.coords_to_point(0, 0, 0),
            end=axes.coords_to_point(*arrow_end),
            color=c_highlight
        )
        # Animate the appearance of space
        self.play(Create(axes), Write(axes_labels), run_time=1.5)
        # Morph values into the geometric arrow
        # We create a temporary line to facilitate the transform from text to 3D arrow shape
        temp_line = Line(vector_values.get_left(), vector_values.get_right(), color=c_highlight)
        self.play(
            ReplacementTransform(vector_values, vector_arrow),
            FadeOut(vector_label),
            run_time=1.5
        )
        # Rotate the view to show 3D nature
        # Since we can't guarantee ThreeDScene class, we rotate the objects
        rotation_group = VGroup(space_group, vector_arrow)
        self.play(
            Rotate(rotation_group, angle=PI/3, axis=UP, about_point=axes.get_origin()),
            run_time=2
        )
        self.play(
            Rotate(rotation_group, angle=PI/4, axis=RIGHT, about_point=axes.get_origin()),
            run_time=2
        )
        self.wait(1)
        
        # Dynamic Duration Hold
        # We wait for the specific audio duration passed by the engine
        self.wait(19.96)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
