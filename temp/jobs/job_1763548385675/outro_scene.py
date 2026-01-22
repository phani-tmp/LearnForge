
from manim import *

class MyScene(Scene):
    def construct(self):
        # Professional outro
        thank_you = Text("Thank You", font_size=72, color=GOLD, weight=BOLD)
        website = Text("careerbuildai.com", font_size=36, color=WHITE)
        website.next_to(thank_you, DOWN, buff=0.5)
        
        self.play(Write(thank_you, run_time=2))
        self.play(Write(website, run_time=1.5))
        self.wait(2)
        self.play(FadeOut(thank_you), FadeOut(website))
