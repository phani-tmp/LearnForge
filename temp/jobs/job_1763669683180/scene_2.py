
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Scene 2: Demonstrate that forc", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Create the Wall (Stationary Object)
        wall = Rectangle(height=6, width=0.5, color=WHITE, fill_opacity=1)
        wall.to_edge(LEFT)
        # Create the Skateboarder (Composite of allowed shapes)
        head = Circle(radius=0.4, color=YELLOW, fill_opacity=1)
        body = Rectangle(height=1.5, width=0.8, color=BLUE, fill_opacity=1)
        body.next_to(head, DOWN, buff=0)
        # Create the Skateboard
        board = Rectangle(height=0.2, width=2.5, color=RED, fill_opacity=1)
        board.next_to(body, DOWN, buff=0.2)
        wheel_1 = Circle(radius=0.25, color=WHITE, fill_opacity=1).align_to(board, DL).shift(DOWN*0.2 + RIGHT*0.2)
        wheel_2 = Circle(radius=0.25, color=WHITE, fill_opacity=1).align_to(board, DR).shift(DOWN*0.2 + LEFT*0.2)
        # Group the skater parts
        skater = VGroup(head, body, board, wheel_1, wheel_2)
        skater.next_to(wall, RIGHT, buff=0.2)
        # Create Force Arrows and Labels
        # Action: Skater pushes wall (Red Arrow pointing Left)
        action_arrow = Arrow(start=skater.get_center(), end=wall.get_right(), color=RED, buff=0.1)
        action_arrow.shift(UP * 0.5)
        action_text = Text("Action: Push", color=RED, font_size=24).next_to(action_arrow, UP)
        # Reaction: Wall pushes skater (Green Arrow pointing Right)
        reaction_arrow = Arrow(start=wall.get_right(), end=skater.get_center(), color=GREEN, buff=0.1)
        reaction_arrow.shift(DOWN * 0.5)
        reaction_text = Text("Reaction: Force", color=GREEN, font_size=24).next_to(reaction_arrow, DOWN)
        # ANIMATION SEQUENCE (approx 7 seconds)
        # 1. Setup Scene (1s)
        self.play(FadeIn(wall), FadeIn(skater), run_time=1)
        # 2. Show Action Force (1.5s)
        self.play(GrowArrow(action_arrow), Write(action_text), run_time=1)
        self.wait(0.5)
        # 3. Show Reaction Force (1.5s)
        self.play(GrowArrow(reaction_arrow), Write(reaction_text), run_time=1)
        self.wait(0.5)
        # 4. Resulting Motion (3s)
        # Forces fade out as the skater rolls away due to the reaction force
        self.play(
            FadeOut(action_arrow), FadeOut(action_text),
            FadeOut(reaction_arrow), FadeOut(reaction_text),
            skater.animate.shift(RIGHT * 6),
            run_time=3
        )
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
