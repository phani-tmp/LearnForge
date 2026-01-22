
from manim import *
class MyScene(Scene):
    def construct(self):
        title = Text("Scene 1: The Imbalance Error -", font_size=36, color=BLUE)
        title.to_edge(UP)
        circle = Circle(radius=1.5, color=BLUE, fill_opacity=0.3)
        square = Square(side_length=2, color=GREEN, fill_opacity=0.3)
        self.play(Write(title))
        self.play(Create(circle))
        self.play(Transform(circle, square))
        self.wait(2) # Fallback wait
        explanation = Text("Educational Content", font_size=24)
        explanation.next_to(square, DOWN)
        self.play(Write(explanation))
        self.wait(2)
        self.play(FadeOut(title), FadeOut(square), FadeOut(explanation))
