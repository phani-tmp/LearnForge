
from manim import *
import sys

# Simple scene to test rendering
class GPUTest(Scene):
    def construct(self):
        c = Circle(color=RED, fill_opacity=0.5)
        s = Square(color=BLUE, fill_opacity=0.5)
        self.play(Create(c))
        self.play(Transform(c, s))
        self.wait(1)

if __name__ == "__main__":
    # This script is meant to be run via command line with manim
    pass
