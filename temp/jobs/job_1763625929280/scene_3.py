
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Scene 3: Illustrate the Softma", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Setup positions
        context_y = DOWN * 2
        output_y = UP * 1.5
        # 1. Create Context Tokens (Bottom Row)
        # Using simple shapes and Text
        txt_1 = Text("The", font_size=24).move_to(LEFT * 3 + context_y)
        circ_1 = Circle(radius=0.6, color=BLUE).move_to(txt_1)
        txt_2 = Text("cat", font_size=24).move_to(ORIGIN + context_y)
        circ_2 = Circle(radius=0.6, color=BLUE).move_to(txt_2)
        txt_3 = Text("sat", font_size=24).move_to(RIGHT * 3 + context_y)
        circ_3 = Circle(radius=0.6, color=BLUE).move_to(txt_3)
        context_group = VGroup(circ_1, txt_1, circ_2, txt_2, circ_3, txt_3)
        context_label = Text("Context Words", font_size=20, color=BLUE).next_to(context_group, DOWN)
        # 2. Create Final Representation Token (Top Row)
        # This represents the new embedding for the word "sat"
        final_txt = Text("sat", font_size=24).move_to(RIGHT * 3 + output_y)
        final_circ = Circle(radius=0.6, color=WHITE).move_to(final_txt)
        final_label = Text("Weighted Sum", font_size=20, color=YELLOW).next_to(final_circ, UP)
        # 3. Create Connecting Lines (Attention Weights)
        # Thickness represents the Softmax score
        # Low attention from "The"
        line_1 = Line(start=circ_1.get_top(), end=final_circ.get_bottom(), color=WHITE, stroke_width=1)
        # High attention from "cat" (Subject relates to verb)
        line_2 = Line(start=circ_2.get_top(), end=final_circ.get_bottom(), color=GREEN, stroke_width=10)
        # Medium attention from "sat" (Self-attention)
        line_3 = Line(start=circ_3.get_top(), end=final_circ.get_bottom(), color=GREEN, stroke_width=5)
        # 4. Animation Sequence
        # Show Context
        self.play(FadeIn(context_group), Write(context_label), run_time=1.5)
        # Show Target
        self.play(FadeIn(final_circ), Write(final_txt), run_time=1.0)
        # Draw Lines (Softmax Visualization)
        # Lines draw from bottom to top to imply information flow
        self.play(
            Create(line_1),
            Create(line_2),
            Create(line_3),
            run_time=2.0
        )
        # Visualizing the Weighted Sum / Absorption
        # The top circle fills with color corresponding to the heavy lines (Green)
        self.play(
            final_circ.animate.set_fill(GREEN, opacity=0.6).set_color(YELLOW),
            Write(final_label),
            run_time=2.0
        )
        self.wait(1)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
