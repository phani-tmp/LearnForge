
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Visualize the initial singular", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # 1. Create the Initial Singularity (A tiny, dense point)
        singularity = Circle(radius=0.05, color=WHITE, fill_opacity=1)
        text_start = Text("Initial Singularity", font_size=32, color=WHITE)
        text_start.next_to(singularity, UP, buff=0.5)
        # Animation: Appear in the void
        self.play(FadeIn(singularity), Write(text_start), run_time=1.5)
        # 2. The Big Bang Explosion
        # The singularity expands into a large universe bubble
        universe = Circle(radius=3.0, color=BLUE, fill_opacity=0.4)
        text_bang = Text("BIG BANG", font_size=60, color=YELLOW)
        # Animation: Rapid expansion and text change
        self.play(
            Transform(singularity, universe),
            Transform(text_start, text_bang),
            run_time=1.0
        )
        # 3. Visualizing the Expansion of Space and Time
        # Arrows moving outward from center to edge
        arrow_up = Arrow(start=ORIGIN, end=UP*2.5, color=RED, buff=0)
        arrow_down = Arrow(start=ORIGIN, end=DOWN*2.5, color=RED, buff=0)
        arrow_left = Arrow(start=ORIGIN, end=LEFT*2.5, color=RED, buff=0)
        arrow_right = Arrow(start=ORIGIN, end=RIGHT*2.5, color=RED, buff=0)
        text_expand = Text("Rapid Expansion", font_size=40, color=GREEN)
        text_expand.move_to(DOWN * 3.5)
        # Animation: Arrows shoot out, final text appears
        self.play(
            Create(arrow_up),
            Create(arrow_down),
            Create(arrow_left),
            Create(arrow_right),
            FadeIn(text_expand),
            run_time=2.0
        )
        # 4. Hold final state
        self.wait(1.5)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
