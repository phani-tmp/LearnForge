from manim import *

class MyScene(Scene):
    def construct(self):
        # Professional guaranteed scene
        title = Text("**Objective 2: Illustrate the Power of M", font_size=36, color=BLUE)
        title.to_edge(UP)
        
        # Simple animated elements
        circle = Circle(radius=1.5, color=BLUE, fill_opacity=0.3)
        square = Square(side_length=2, color=GREEN, fill_opacity=0.3)
        
        # Smooth animations
        self.play(Write(title))
        self.play(Create(circle))
        self.play(Transform(circle, square))
        self.wait(1)
        
        # Explanation
        explanation = Text("Educational Content", font_size=24)
        explanation.next_to(square, DOWN)
        self.play(Write(explanation))
        self.wait(1)
        
        # Clean exit
        self.play(
            FadeOut(title),
            FadeOut(square),
            FadeOut(explanation)
        )