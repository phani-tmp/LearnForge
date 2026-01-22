
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("SLO 6: The Encoder Stack: Stru", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Define styling constants
        block_color = BLUE
        stroke_color = TEAL
        text_color = WHITE
        highlight_color = YELLOW
        # Create the container for the 6 layers
        stack = VGroup()
        # Generate 6 Identical Layers using a loop
        for i in range(6):
            # Create the rectangular block
            rect = Rectangle(
                height=0.8, 
                width=4.5, 
                color=stroke_color, 
                fill_color=block_color, 
                fill_opacity=0.5
            )
            # Add rounded corners for a modern look
            rect.round_corners(radius=0.1)
            # Create Label (Text only, no LaTeX)
            label = Text(f"Encoder Layer {i+1}", font_size=24, color=text_color)
            # Group rect and label
            layer_group = VGroup(rect, label)
            stack.add(layer_group)
        # Arrange the layers vertically with spacing
        stack.arrange(UP, buff=0.1)
        # Center the stack on screen
        stack.move_to(ORIGIN)
        # Create the annotation (Bracket and Text)
        # Using Lines to construct a bracket manually to avoid LaTeX dependencies
        bracket_height = stack.get_height()
        bracket_x = stack.get_right()[0] + 0.3
        bracket_line = Line(
            start=[bracket_x, stack.get_top()[1], 0],
            end=[bracket_x, stack.get_bottom()[1], 0],
            color=highlight_color
        )
        top_tick = Line(
            start=[bracket_x, stack.get_top()[1], 0],
            end=[bracket_x - 0.1, stack.get_top()[1], 0],
            color=highlight_color
        )
        bottom_tick = Line(
            start=[bracket_x, stack.get_bottom()[1], 0],
            end=[bracket_x - 0.1, stack.get_bottom()[1], 0],
            color=highlight_color
        )
        bracket = VGroup(bracket_line, top_tick, bottom_tick)
        annotation_text = Text("Nx = 6", font_size=36, color=highlight_color)
        annotation_desc = Text("Identical Layers", font_size=24, color=highlight_color)
        annotation_group = VGroup(annotation_text, annotation_desc).arrange(DOWN, buff=0.1)
        annotation_group.next_to(bracket, RIGHT)
        # --- ANIMATION SEQUENCE (approx 8 seconds) ---
        # 1. Introduce the first base layer
        self.play(
            FadeIn(stack[0], shift=UP),
            run_time=1.0
        )
        # 2. Stack the remaining 5 layers sequentially
        # We shift the whole stack down slightly as it grows to keep it centered
        for i in range(1, 6):
            self.play(
                FadeIn(stack[i], shift=DOWN),
                run_time=0.5
            )
        # 3. Show the bracket and the "Nx = 6" text
        self.play(
            Create(bracket),
            Write(annotation_group),
            run_time=1.5
        )
        # 4. Highlight the stack to emphasize the structure
        self.play(
            stack.animate.set_stroke(color=highlight_color, width=3),
            run_time=1.0
        )
        # 5. Brief pause to read
        self.wait(2.0)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
