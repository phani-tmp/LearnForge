
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        header = Text("Summary", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        self.wait(1)
        self.play(*[FadeOut(mob) for mob in self.mobjects if mob != header])
