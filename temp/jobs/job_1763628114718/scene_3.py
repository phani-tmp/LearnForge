
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Scene 3: Display the resulting", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # 1. Setup Title and Sentence
        title = Text("Attention Matrix: Resolving Dependencies", font_size=36, color=BLUE)
        title.to_edge(UP)
        # Sentence: "The animal tired so it slept"
        # We focus on 'it' resolving to 'animal'
        words = ["The", "animal", "tired", "so", "it", "slept"]
        sentence = VGroup()
        for word in words:
            sentence.add(Text(word, font_size=28, color=WHITE))
        sentence.arrange(RIGHT, buff=0.5)
        sentence.next_to(title, DOWN, buff=0.5)
        # 2. Build the Matrix (Heatmap) manually using Squares
        # 6x6 grid representing attention scores
        matrix_group = VGroup()
        grid_squares = [] # To access specific cells later
        # Create a 6x6 grid of squares
        for i in range(6):
            row = []
            for j in range(6):
                # Default state: Low attention (Dark Blue/Transparent)
                sq = Square(side_length=0.4, color=BLUE, stroke_width=1, fill_opacity=0.2)
                # Position logic
                sq.move_to(np.array([j * 0.4, -i * 0.4, 0]))
                matrix_group.add(sq)
                row.append(sq)
            grid_squares.append(row)
        matrix_group.move_to(DOWN * 1.0)
        # Labels for the matrix
        row_label = Text("Query: 'it'", font_size=20, color=YELLOW).next_to(matrix_group, LEFT)
        col_label = Text("Key: Context", font_size=20, color=YELLOW).next_to(matrix_group, UP)
        # 3. Animation Sequence
        # Phase 1: Show Context (2s)
        self.play(Write(title), FadeIn(sentence))
        self.play(Create(matrix_group), Write(row_label), Write(col_label))
        # Phase 2: Calculate Attention (Dynamic Heatmap) (2s)
        # We focus on Row 4 (Index 4 corresponding to "it")
        # We highlight interaction with Col 1 ("animal") and Col 2 ("tired")
        # Define the "High Attention" cell (it -> animal)
        cell_it_animal = grid_squares[4][1] 
        # Define "Medium Attention" cell (it -> tired)
        cell_it_tired = grid_squares[4][2]
        # Create highlighted versions
        high_heat = Square(side_length=0.4, color=RED, fill_opacity=1.0, stroke_width=0)
        high_heat.move_to(cell_it_animal.get_center())
        med_heat = Square(side_length=0.4, color=YELLOW, fill_opacity=0.6, stroke_width=0)
        med_heat.move_to(cell_it_tired.get_center())
        # Create connection arrows in the sentence
        # Arrow from "it" (index 4) to "animal" (index 1)
        arrow_primary = Arrow(
            start=sentence[4].get_bottom() + DOWN*0.1, 
            end=sentence[1].get_bottom() + DOWN*0.1, 
            color=RED, 
            buff=0.1,
            stroke_width=4
        )
        # Arrow from "it" (index 4) to "tired" (index 2)
        arrow_secondary = Arrow(
            start=sentence[4].get_bottom() + DOWN*0.1, 
            end=sentence[2].get_bottom() + DOWN*0.1, 
            color=YELLOW, 
            buff=0.1, 
            stroke_width=2
        )
        # Explanatory text
        resolving_text = Text("Resolving: 'it' == 'animal'", font_size=24, color=RED)
        resolving_text.next_to(matrix_group, RIGHT)
        # Phase 3: Apply Attention (3s)
        self.play(
            # 1. Heatmap activates
            Transform(cell_it_animal, high_heat),
            Transform(cell_it_tired, med_heat),
            # 2. Lines appear to show dependency
            GrowArrow(arrow_primary),
            FadeIn(arrow_secondary),
            # 3. Text explanation
            Write(resolving_text),
            # 4. Colorize text to match
            sentence[1].animate.set_color(RED), # animal
            sentence[4].animate.set_color(RED), # it
            run_time=3
        )
        self.wait(1)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
