
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Apply Newton's Third Law to co", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # 1. Setup Title and Rocket Object
        title = Text("Newton's Third Law", color=WHITE).scale(0.9).to_edge(UP)
        rocket = Rectangle(height=2.0, width=1.0, color=BLUE, fill_opacity=0.8).move_to(ORIGIN)
        # 2. Define Action Components (Thrust Downward)
        # Simple circles representing engine exhaust
        exhaust = VGroup(*[Circle(radius=0.15, color=YELLOW, fill_opacity=1) for _ in range(3)])
        exhaust.arrange(RIGHT, buff=0.1).next_to(rocket, DOWN)
        thrust_arrow = Arrow(start=rocket.get_bottom(), end=rocket.get_bottom() + DOWN * 1.8, color=RED, buff=0.1)
        thrust_text = Text("Action: Thrust", color=RED).scale(0.6).next_to(thrust_arrow, LEFT)
        # 3. Define Reaction Components (Lift Upward)
        lift_arrow = Arrow(start=rocket.get_center(), end=rocket.get_center() + UP * 2.2, color=GREEN, buff=0.1)
        lift_text = Text("Reaction: Lift", color=GREEN).scale(0.6).next_to(lift_arrow, RIGHT)
        # Animation Sequence (Total ~7 seconds)
        # Phase 1: Introduction (1.5s)
        self.play(Write(title), Create(rocket), run_time=1.5)
        # Phase 2: Action - Engine fires down (2.0s)
        self.play(
            FadeIn(exhaust, shift=DOWN * 0.5),
            Create(thrust_arrow),
            Write(thrust_text),
            run_time=2.0
        )
        # Phase 3: Reaction - Force applies up (1.5s)
        self.play(
            Create(lift_arrow),
            Write(lift_text),
            run_time=1.5
        )
        # Phase 4: Result - Rocket launches (2.0s)
        self.play(
            VGroup(rocket, lift_arrow, lift_text).animate.shift(UP * 3.5),
            VGroup(exhaust, thrust_arrow, thrust_text).animate.shift(DOWN * 1).set_opacity(0),
            run_time=2.0
        )
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
