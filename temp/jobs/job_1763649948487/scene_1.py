
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Define Newton's Third Law by i", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Setup the static environment
        title = Text("Newton's 3rd Law", color=WHITE).to_edge(UP)
        floor = Line(start=LEFT * 7, end=RIGHT * 7, color=WHITE).shift(DOWN * 2.5)
        wall = Rectangle(height=4, width=0.5, color=BLUE, fill_opacity=1).move_to(RIGHT * 4 + DOWN * 0.5)
        # Construct the "Skateboarder" using simple shapes
        head = Circle(radius=0.4, color=YELLOW, fill_opacity=1)
        body = Line(start=UP*0.4, end=DOWN*0.6, color=YELLOW)
        board = Rectangle(width=2, height=0.3, color=RED, fill_opacity=1)
        # Group the skater parts to move them together
        skater = VGroup(head, body, board).arrange(DOWN, buff=0).next_to(floor, UP, buff=0).shift(LEFT * 4)
        # Define the Action/Reaction Force vectors and labels
        # Action: Pushing into the wall (Right)
        action_arrow = Arrow(start=LEFT, end=RIGHT, color=RED, buff=0).next_to(wall, LEFT, buff=0.1).shift(UP)
        action_label = Text("Action", color=RED, font_size=30).next_to(action_arrow, UP)
        # Reaction: Pushing back on the skater (Left)
        reaction_arrow = Arrow(start=RIGHT, end=LEFT, color=GREEN, buff=0).next_to(action_arrow, LEFT, buff=0)
        reaction_label = Text("Reaction", color=GREEN, font_size=30).next_to(reaction_arrow, UP)
        # Animation Sequence (Total approx 7 seconds)
        # 1. Setup Scene (1s)
        self.play(Write(title), Create(floor), FadeIn(wall), FadeIn(skater), run_time=1)
        # 2. Skater approaches the wall (1.5s)
        self.play(skater.animate.next_to(wall, LEFT, buff=0.1).shift(DOWN * 1.45), run_time=1.5)
        # 3. Show the Simultaneous Forces (2s)
        self.play(
            GrowArrow(action_arrow),
            Write(action_label),
            run_time=1
        )
        self.play(
            GrowArrow(reaction_arrow),
            Write(reaction_label),
            run_time=1
        )
        # 4. Resulting Motion (Reaction moves skater back) (2s)
        self.play(
            skater.animate.shift(LEFT * 5),
            FadeOut(action_arrow),
            FadeOut(action_label),
            FadeOut(reaction_arrow),
            FadeOut(reaction_label),
            run_time=2
        )
        self.wait(0.5)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
