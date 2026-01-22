
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Define Newton's Third Law of M", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # 1. Title Setup
        title = Text("Newton's Third Law", color=YELLOW, font_size=40).to_edge(UP)
        self.play(Write(title), run_time=1.0)
        # 2. Create Interacting Objects (Blue and Green squares touching)
        # Replaced Circles with Squares as requested
        obj_1 = Square(side_length=1.6, color=BLUE, fill_opacity=0.5).shift(LEFT * 0.85)
        obj_2 = Square(side_length=1.6, color=GREEN, fill_opacity=0.5).shift(RIGHT * 0.85)
        # Labels for objects
        label_1 = Text("A", color=WHITE, font_size=24).move_to(obj_1.get_center())
        label_2 = Text("B", color=WHITE, font_size=24).move_to(obj_2.get_center())
        self.play(
            FadeIn(obj_1), FadeIn(label_1),
            FadeIn(obj_2), FadeIn(label_2),
            run_time=1.5
        )
        # 3. Visualize Forces (Action and Reaction Arrows)
        # Action: Force pushing Right
        action_arrow = Arrow(start=ORIGIN, end=RIGHT * 2.5, color=RED, buff=0.1)
        action_text = Text("Action", color=RED, font_size=24).next_to(action_arrow, UP)
        # Reaction: Force pushing Left (Equal length, opposite direction)
        reaction_arrow = Arrow(start=ORIGIN, end=LEFT * 2.5, color=RED, buff=0.1)
        reaction_text = Text("Reaction", color=RED, font_size=24).next_to(reaction_arrow, UP)
        self.play(
            Create(action_arrow), Write(action_text),
            Create(reaction_arrow), Write(reaction_text),
            run_time=2.0
        )
        # 4. Definition Text
        definition = Text(
            "Equal Magnitude, Opposite Direction",
            color=WHITE,
            font_size=32
        ).to_edge(DOWN)
        self.play(Write(definition), run_time=2.0)
        self.wait(1.0)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
