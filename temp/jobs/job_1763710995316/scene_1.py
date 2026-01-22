
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Students will define Newton's ", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Setup text elements
        title = Text("Newton's Third Law", font_size=40, color=WHITE).to_edge(UP)
        subtitle = Text("Action = Equal & Opposite Reaction", font_size=30, color=WHITE).next_to(title, DOWN)
        # Setup objects (Student A and Student B representation)
        circle_a = Circle(radius=1, color=BLUE, fill_opacity=0.5).shift(LEFT * 2.5)
        text_a = Text("A", font_size=36, color=WHITE).move_to(circle_a)
        group_a = VGroup(circle_a, text_a)
        circle_b = Circle(radius=1, color=GREEN, fill_opacity=0.5).shift(RIGHT * 2.5)
        text_b = Text("B", font_size=36, color=WHITE).move_to(circle_b)
        group_b = VGroup(circle_b, text_b)
        # Setup Force Arrows
        # Action: A pushes B (Force goes Right)
        arrow_action = Arrow(start=LEFT, end=RIGHT, color=RED, buff=0).next_to(circle_a, UP).shift(RIGHT * 1.5)
        label_action = Text("Action Force", font_size=24, color=RED).next_to(arrow_action, UP)
        # Reaction: B pushes A (Force goes Left)
        arrow_reaction = Arrow(start=RIGHT, end=LEFT, color=YELLOW, buff=0).next_to(circle_b, DOWN).shift(LEFT * 1.5)
        label_reaction = Text("Reaction Force", font_size=24, color=YELLOW).next_to(arrow_reaction, DOWN)
        # Animation Sequence (Total approx 7 seconds)
        self.play(Write(title), FadeIn(subtitle), run_time=1.5)
        self.play(Create(group_a), Create(group_b), run_time=1.0)
        # Collision simulation
        self.play(
            group_a.animate.shift(RIGHT * 1.5),
            group_b.animate.shift(LEFT * 1.5),
            run_time=1.0
        )
        # Show Forces
        self.play(
            Create(arrow_action), Write(label_action),
            Create(arrow_reaction), Write(label_reaction),
            run_time=2.0
        )
        self.wait(1)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
