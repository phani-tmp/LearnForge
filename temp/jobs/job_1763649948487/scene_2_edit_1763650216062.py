
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Demonstrate how equal and oppo", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Setup the environment
        ground = Line(start=LEFT*4, end=RIGHT*4, color=GREEN).shift(DOWN*2.5)
        # Replaced vertical Rectangle with Square as requested
        rocket = Square(side_length=2.0, color=BLUE, fill_opacity=0.8)
        rocket.next_to(ground, UP, buff=0)
        label = Text("ROCKET", font_size=24, color=WHITE).move_to(rocket)
        # Introduction (1.5s)
        self.play(Create(ground), FadeIn(rocket), Write(label), run_time=1.5)
        # Action Force: Gas pushing down (1.5s)
        action_arrow = Arrow(start=UP, end=DOWN, color=RED).next_to(rocket, DOWN, buff=0)
        action_text = Text("ACTION: GAS DOWN", font_size=24, color=RED).next_to(action_arrow, RIGHT)
        self.play(Create(action_arrow), Write(action_text), run_time=1.5)
        # Reaction Force: Rocket pushing up (1.5s)
        reaction_arrow = Arrow(start=DOWN, end=UP, color=YELLOW).move_to(rocket)
        reaction_text = Text("REACTION: GO UP", font_size=24, color=YELLOW).next_to(rocket, LEFT)
        self.play(Create(reaction_arrow), Write(reaction_text), run_time=1.5)
        # Launch Animation (3s)
        self.play(
            rocket.animate.shift(UP*5),
            label.animate.shift(UP*5),
            reaction_arrow.animate.shift(UP*5),
            reaction_text.animate.shift(UP*5),
            action_arrow.animate.shift(DOWN*2).set_opacity(0),
            action_text.animate.set_opacity(0),
            FadeOut(ground),
            run_time=3
        )
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
