from manim import *
class MyScene(Scene):
    def construct(self):
        # Test 1: Trivial
        eq1 = MathTex("x")
        self.add(eq1)
        self.wait(1)
