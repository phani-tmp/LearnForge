
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Visualize the limitations of f", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # 0. Setup Background Circles (New Addition)
        bg_circles = VGroup()
        # Create a grid of faint white circles to serve as background
        for x in range(-6, 8, 3):
            for y in range(-4, 5, 2):
                circ = Circle(radius=0.6, color=WHITE)
                circ.set_stroke(opacity=0.15) # Low opacity so they don't distract
                circ.move_to([x, y, 0])
                bg_circles.add(circ)
        self.add(bg_circles)
        # 1. Setup the Input Sequence (The Encoder side)
        # We use squares to represent distinct pieces of information (words/tokens)
        in1 = Square(side_length=1, color=BLUE).shift(LEFT * 5)
        t1 = Text("Data", font_size=20, color=WHITE).move_to(in1)
        in2 = Square(side_length=1, color=BLUE).next_to(in1, RIGHT, buff=0.5)
        t2 = Text("Is", font_size=20, color=WHITE).move_to(in2)
        in3 = Square(side_length=1, color=BLUE).next_to(in2, RIGHT, buff=0.5)
        t3 = Text("Long", font_size=20, color=WHITE).move_to(in3)
        input_group = VGroup(in1, t1, in2, t2, in3, t3)
        # 2. Setup the Context Vector (The Bottleneck)
        # A single fixed-size rectangle that must hold all info
        context_rect = Rectangle(width=1.5, height=1.5, color=YELLOW).move_to(ORIGIN)
        context_text = Text("Fixed\nVector", font_size=18, color=YELLOW).move_to(context_rect)
        bottleneck_label = Text("Bottleneck!", color=RED, font_size=24).next_to(context_rect, UP)
        # 3. Setup the Output (The Decoder side)
        arrow = Arrow(start=RIGHT * 0.8, end=RIGHT * 3, color=WHITE)
        out_box = Square(side_length=1.5, color=GREEN).next_to(arrow, RIGHT)
        out_text = Text("?", font_size=40, color=WHITE).move_to(out_box)
        # --- ANIMATION SEQUENCE (6-8 seconds) ---
        # A. Show Inputs (1.5s)
        self.play(Create(input_group), run_time=1.5)
        # B. Compress Inputs into Fixed Context (2.0s)
        # This visualizes the "squashing" of information into a fixed size
        self.play(
            Transform(input_group, context_rect),
            FadeIn(context_text),
            run_time=2
        )
        # C. Show the Limitation (1.5s)
        # The vector turns RED to indicate information loss/overflow
        self.play(
            input_group.animate.set_color(RED), # The transformed inputs
            context_text.animate.set_color(RED),
            Write(bottleneck_label),
            run_time=1.5
        )
        # D. Attempt to Decode (1.5s)
        # Show the output trying to generate but finding missing info (?)
        self.play(
            Create(arrow),
            Create(out_box),
            Write(out_text),
            run_time=1.5
        )
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
