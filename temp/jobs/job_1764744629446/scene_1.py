
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("SLO 1: Limitations of Recurren", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Setup main groups
        rnn_cells = VGroup(*[Square(side_length=1.2, color=BLUE, fill_opacity=0.2) for _ in range(5)])
        rnn_cells.arrange(RIGHT, buff=1.0)
        rnn_cells.shift(UP * 0.5)
        # Input words (Simple vocabulary)
        words = ["The", "cat", "sat", "on", "mat"]
        inputs = VGroup()
        for i, word in enumerate(words):
            t = Text(word, font_size=24, color=WHITE)
            t.next_to(rnn_cells[i], DOWN, buff=0.5)
            inputs.add(t)
        # Hidden state arrows connecting cells
        arrows = VGroup()
        for i in range(4):
            a = Arrow(rnn_cells[i].get_right(), rnn_cells[i+1].get_left(), buff=0.1, color=GREY, max_tip_length_to_length_ratio=0.15)
            arrows.add(a)
        # Title
        title = Text("Sequential Processing", font_size=36, color=TEAL).to_edge(UP)
        subtitle = Text("Waiting for previous step...", font_size=24, color=YELLOW).next_to(title, DOWN)
        # Initial Scene Setup
        self.play(Write(title), run_time=1.0)
        # Animation: Sequential Processing Loop
        # We animate the flow: Input -> Cell -> Arrow -> Next Cell
        # Total time budget for loop: ~7 seconds
        memory_dot = Circle(radius=0.15, color=YELLOW, fill_opacity=1)
        memory_dot.move_to(rnn_cells[0].get_center())
        # Step 1: First cell
        self.play(
            FadeIn(rnn_cells[0], shift=UP),
            FadeIn(inputs[0], shift=UP),
            FadeIn(memory_dot),
            run_time=1.0
        )
        # Steps 2-5: Propagation
        for i in range(4):
            # Determine fading color for memory loss visualization
            # Starts Yellow, fades to dark Grey/Red
            fade_color = interpolate_color(YELLOW, RED_E, (i+1)/4)
            # Create the arrow to the next cell
            current_arrow = arrows[i].copy()
            current_arrow.set_color(YELLOW) # Active transmission
            self.play(
                Create(current_arrow),
                memory_dot.animate.move_to(rnn_cells[i+1].get_center()).set_color(fade_color),
                run_time=0.8
            )
            # The arrow cools down after transmission
            self.play(
                current_arrow.animate.set_color(GREY_B),
                FadeIn(rnn_cells[i+1], shift=UP),
                FadeIn(inputs[i+1], shift=UP),
                run_time=0.6
            )
            # Show subtitle only on first transition to emphasize the wait
            if i == 0:
                self.play(FadeIn(subtitle), run_time=0.5)
        # Emphasize Memory Constraint
        # The dot at the end is now Red/Dark, signifying information loss from the start
        memory_label = Text("Memory Fades", font_size=24, color=RED).next_to(memory_dot, UP, buff=0.2)
        cross_line = Line(start=rnn_cells[0].get_center(), end=rnn_cells[4].get_center(), color=RED, stroke_width=2)
        cross = VGroup(
            Line(LEFT, RIGHT).rotate(PI/4),
            Line(LEFT, RIGHT).rotate(-PI/4)
        ).scale(0.5).set_color(RED).move_to(title.get_right() + RIGHT)
        parallel_text = Text("Parallelization", font_size=24, color=RED).next_to(cross, DOWN, buff=0.1)
        self.play(
            FadeOut(subtitle),
            Transform(title, Text("Long-term Dependency Issue", font_size=36, color=RED).to_edge(UP)),
            memory_dot.animate.scale(0.5).set_opacity(0.5), # Dot shrinks
            Write(memory_label),
            run_time=2.0
        )
        # Final Visualization: Cannot Parallelize
        # Draw a box around the whole sequence indicating it's a locked chain
        chain_box = SurroundingRectangle(VGroup(rnn_cells, arrows), color=RED, buff=0.2)
        self.play(
            Create(chain_box),
            Write(parallel_text),
            Create(cross),
            run_time=2.0
        )
        self.wait(1.0)
        
        # Dynamic Duration Hold
        # We wait for the specific audio duration passed by the engine
        self.wait(12.856)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
