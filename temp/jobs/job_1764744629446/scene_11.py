
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("SLO 11: Residual Connections a", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Guaranteed Fallback
        title = Text("Fallback", font_size=36, color=BLUE)
        title.to_edge(UP)
        circle = Circle(radius=1.5, color=BLUE, fill_opacity=0.3)
        square = Square(side_length=2.5, color=GREEN, fill_opacity=0.3)
        self.play(Write(title), Create(circle))
        self.play(Transform(circle, square))
        # self.wait() is handled by the template now
        self.play(FadeOut(title), FadeOut(circle))
        
        # Dynamic Duration Hold
        # We wait for the specific audio duration passed by the engine
        self.wait(12.952)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
