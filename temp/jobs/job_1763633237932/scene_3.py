
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Scene 3: Apply the law to prop", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Setup the scene objects
        ground = Line(start=LEFT * 4, end=RIGHT * 4, color=WHITE).shift(DOWN * 3)
        rocket = Rectangle(width=1.2, height=2.5, color=BLUE, fill_opacity=0.8)
        rocket.next_to(ground, UP, buff=0)
        # Prepare Action components (Gas and Downward Force)
        gas_particles = VGroup(*[
            Circle(radius=0.15, color=YELLOW, fill_opacity=0.8).move_to(rocket.get_bottom()) 
            for _ in range(5)
        ])
        action_arrow = Arrow(start=rocket.get_bottom(), end=rocket.get_bottom() + DOWN * 2, color=RED, buff=0.1)
        action_text = Text("Action: Gas Down", font_size=30, color=RED).next_to(action_arrow, RIGHT)
        # Prepare Reaction components (Upward Thrust)
        reaction_arrow = Arrow(start=rocket.get_center(), end=rocket.get_center() + UP * 2.5, color=GREEN, buff=0)
        reaction_text = Text("Reaction: Thrust Up", font_size=30, color=GREEN).next_to(reaction_arrow, RIGHT)
        # Animation Sequence (Total ~7 seconds)
        # 1. Introduce Rocket (1s)
        self.play(Create(ground), FadeIn(rocket), run_time=1)
        # 2. Action: Expel gas downward (2s)
        self.play(
            Create(action_arrow),
            Write(action_text),
            # Move particles down and spread slightly
            *[
                p.animate.shift(DOWN * 2 + RIGHT * (i - 2) * 0.3).set_opacity(0) 
                for i, p in enumerate(gas_particles)
            ],
            run_time=2
        )
        # 3. Reaction: Show resulting upward force (2s)
        self.play(
            Create(reaction_arrow),
            Write(reaction_text),
            run_time=2
        )
        # 4. Result: Launch (2s)
        self.play(
            rocket.animate.shift(UP * 5),
            reaction_arrow.animate.shift(UP * 5),
            reaction_text.animate.shift(UP * 5),
            FadeOut(action_arrow),
            FadeOut(action_text),
            FadeOut(ground),
            run_time=2
        )
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
