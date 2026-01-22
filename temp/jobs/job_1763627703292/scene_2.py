
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Visualize the calculation of a", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Setup input sequence tokens (Squares)
        tokens = ["Input", "Focus", "Data"]
        input_group = VGroup()
        for i, text in enumerate(tokens):
            box = Square(side_length=1.5, color=BLUE)
            label = Text(text, font_size=24, color=WHITE)
            token = VGroup(box, label).move_to(UP * 2 + LEFT * (3 - i * 3))
            input_group.add(token)
        # Setup decoder state (Circle)
        decoder_circle = Circle(radius=0.8, color=RED)
        decoder_text = Text("Next?", font_size=24, color=WHITE)
        decoder = VGroup(decoder_circle, decoder_text).move_to(DOWN * 2)
        # Animation 1: Introduce elements (1.5s)
        self.play(
            Create(input_group),
            FadeIn(decoder),
            run_time=1.5
        )
        # Create initial connections (attention lines)
        lines = VGroup()
        for token in input_group:
            # Connect decoder to bottom of each input box
            line = Line(
                start=decoder.get_top(),
                end=token.get_bottom(),
                color=WHITE,
                stroke_width=2
            )
            lines.add(line)
        # Animation 2: Show calculation lines (1s)
        calc_label = Text("Calculating Alignment...", font_size=20, color=WHITE).next_to(decoder, UP, buff=0.5)
        self.play(
            Create(lines),
            Write(calc_label),
            run_time=1.0
        )
        # Logic: Focus heavily on the middle token ("Focus")
        # High score = Yellow/Thick, Low score = Green/Thin
        target_index = 1 
        # Prepare transformations for alignment scores
        lines_weighted = VGroup()
        for i, line in enumerate(lines):
            if i == target_index:
                # High attention score
                new_line = Line(
                    line.get_start(), line.get_end(), 
                    color=YELLOW, stroke_width=10
                )
            else:
                # Low attention score
                new_line = Line(
                    line.get_start(), line.get_end(), 
                    color=GREEN, stroke_width=1, stroke_opacity=0.3
                )
            lines_weighted.add(new_line)
        # Animation 3: Apply weights and highlight relevant token (2.5s)
        score_label = Text("High Score!", font_size=20, color=YELLOW).move_to(calc_label)
        target_box = input_group[target_index][0] # Access the square of the middle token
        self.play(
            Transform(lines, lines_weighted),
            Transform(calc_label, score_label),
            target_box.animate.set_fill(YELLOW, opacity=0.5).set_stroke(YELLOW),
            run_time=2.5
        )
        # Animation 4: Generate output based on focus (1s)
        final_word = Text("Output", font_size=24, color=WHITE)
        self.play(
            Transform(decoder_text, final_word),
            FadeOut(lines),
            FadeOut(score_label),
            run_time=1.0
        )
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
