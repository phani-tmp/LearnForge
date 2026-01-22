
from manim import *
class MyScene(Scene):
    def construct(self):
        title = Text("Educational Content", font_size=60, color=BLUE, weight=BOLD)
        subtitle = Text("Presented by CareerBuildAI", font_size=36, color=WHITE)
        subtitle.next_to(title, DOWN, buff=0.5)
        self.play(Write(title), run_time=1.5)
        self.play(FadeIn(subtitle), run_time=1)
        self.wait(1)
        self.play(FadeOut(title), FadeOut(subtitle))
