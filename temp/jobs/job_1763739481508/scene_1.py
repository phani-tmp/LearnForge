
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Define the concept of Action a", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # 1. Setup the Balloon (Circle + Rectangle Nozzle)
        balloon_body = Circle(radius=1.0, color=BLUE, fill_opacity=0.6)
        nozzle = Rectangle(width=0.2, height=0.4, color=BLUE, fill_opacity=0.6)
        nozzle.next_to(balloon_body, LEFT, buff=0)
        balloon = VGroup(balloon_body, nozzle).move_to(LEFT * 2)
        # 2. Define Action Elements (Red Arrow Backward)
        action_arrow = Arrow(start=RIGHT, end=LEFT, color=RED, buff=0)
        action_arrow.next_to(nozzle, LEFT, buff=0.1)
        action_label = Text("Action: Air pushes back", font_size=24, color=RED)
        action_label.next_to(action_arrow, DOWN)
        # 3. Define Reaction Elements (Green Arrow Forward)
        reaction_arrow = Arrow(start=LEFT, end=RIGHT, color=GREEN, buff=0)
        reaction_arrow.move_to(balloon_body.get_center())
        reaction_label = Text("Reaction: Balloon moves forward", font_size=24, color=GREEN)
        reaction_label.next_to(balloon_body, UP)
        # 4. Animation Sequence (Total approx 7 seconds)
        # Introduce the balloon
        self.play(FadeIn(balloon), run_time=1.0)
        # Step 1: Action (Air rushing out)
        self.play(
            GrowArrow(action_arrow),
            Write(action_label),
            run_time=1.5
        )
        # Step 2: Reaction (Force on balloon)
        self.play(
            GrowArrow(reaction_arrow),
            Write(reaction_label),
            run_time=1.5
        )
        # Step 3: Propel the balloon forward
        # We group the moving parts (balloon + reaction indicators)
        moving_parts = VGroup(balloon, reaction_arrow, reaction_label)
        self.play(
            moving_parts.animate.shift(RIGHT * 6),
            FadeOut(action_arrow),
            FadeOut(action_label),
            run_time=3.0,
            rate_func=linear
        )
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
