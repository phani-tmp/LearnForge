
from manim import *

class IntroScene(Scene):
    def construct(self):
        # Professional intro animation
        title = Text("Educational Content", font_size=60, color=BLUE, weight=BOLD)
        subtitle = Text("Presented by CareerBuildAI", font_size=36, color=WHITE)
        subtitle.next_to(title, DOWN, buff=0.5)
        
        # Animated elements
        circles = VGroup(*[
            Circle(radius=0.4, color=color, fill_opacity=0.2)
            .shift(pos) for color, pos in [
                (BLUE, [-4, 2, 0]), (GREEN, [4, 2, 0]), 
                (YELLOW, [-4, -2, 0]), (RED, [4, -2, 0])
            ]
        ])
        
        self.play(LaggedStartMap(FadeIn, circles, lag_ratio=0.3))
        self.play(Write(title), run_time=2)
        self.play(Write(subtitle), run_time=1.5)
        self.wait(1)
        self.play(
            FadeOut(title),
            FadeOut(subtitle),
            LaggedStartMap(FadeOut, circles, lag_ratio=0.2)
        )
