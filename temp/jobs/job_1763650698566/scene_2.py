
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Identify action-reaction force", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # 1. Create the environment
        wall = Rectangle(height=4, width=0.5, color=BLUE, fill_opacity=0.8)
        wall.to_edge(LEFT, buff=1)
        floor = Line(start=LEFT*7, end=RIGHT*7, color=WHITE)
        floor.shift(DOWN * 2)
        # 2. Create the skater (represented by geometry)
        # Using a Rectangle for the board and Circle for the body
        board = Rectangle(height=0.2, width=1.5, color=WHITE, fill_opacity=1)
        board.next_to(floor, UP, buff=0)
        board.next_to(wall, RIGHT, buff=0.1)
        body = Circle(radius=0.5, color=YELLOW, fill_opacity=1)
        body.next_to(board, UP, buff=0)
        skater_group = VGroup(board, body)
        # 3. Define Forces (Action and Reaction)
        # Action: Skater pushes Wall (Left)
        action_arrow = Arrow(start=body.get_center(), end=wall.get_center(), color=RED, buff=0.2)
        action_arrow.shift(UP * 0.3) # Shift up slightly to separate
        action_label = Text("Action: Push", color=RED, font_size=24)
        action_label.next_to(action_arrow, UP)
        # Reaction: Wall pushes Skater (Right)
        reaction_arrow = Arrow(start=wall.get_center(), end=body.get_center() + RIGHT, color=GREEN, buff=0.2)
        reaction_arrow.shift(DOWN * 0.3) # Shift down slightly
        reaction_label = Text("Reaction: Move", color=GREEN, font_size=24)
        reaction_label.next_to(reaction_arrow, DOWN)
        # 4. Animation Sequence (Total ~7 seconds)
        # Scene Setup (1s)
        self.play(
            FadeIn(wall), 
            Create(floor), 
            FadeIn(skater_group),
            run_time=1
        )
        # Show Action Force (1.5s)
        self.play(
            Create(action_arrow), 
            Write(action_label),
            run_time=1.5
        )
        # Show Reaction Force (1.5s)
        self.play(
            Create(reaction_arrow), 
            Write(reaction_label),
            run_time=1.5
        )
        # Dynamic Result: Skater moves right due to reaction (2s)
        self.play(
            skater_group.animate.shift(RIGHT * 5),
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
