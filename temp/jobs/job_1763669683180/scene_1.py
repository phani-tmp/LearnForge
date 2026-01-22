
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Scene 1: Visualize the fundame", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Setup Balloon shape using basic geometry
        balloon_body = Circle(radius=1.2, color=BLUE, fill_opacity=0.6)
        balloon_neck = Rectangle(width=0.4, height=0.6, color=BLUE, fill_opacity=0.6)
        balloon_neck.next_to(balloon_body, LEFT, buff=-0.1)
        balloon = VGroup(balloon_body, balloon_neck).move_to(LEFT)
        # Setup Action elements (Red)
        arrow_action = Arrow(start=RIGHT, end=LEFT, color=RED).next_to(balloon_neck, LEFT)
        text_action = Text("Action: Air Pushes Back", color=RED, font_size=24).next_to(arrow_action, DOWN)
        # Setup Reaction elements (Green)
        arrow_reaction = Arrow(start=LEFT, end=RIGHT, color=GREEN).next_to(balloon_body, RIGHT)
        text_reaction = Text("Reaction: Balloon Moves Forward", color=GREEN, font_size=24).next_to(arrow_reaction, DOWN)
        # Setup Air Particles (White circles inside the neck initially)
        particles = VGroup(*[Circle(radius=0.05, color=WHITE, fill_opacity=1) for _ in range(10)])
        particles.arrange_in_grid(rows=2, cols=5, buff=0.1)
        particles.move_to(balloon_neck.get_center())
        # Animation Sequence (Total ~7 seconds)
        # 1. Introduce Object (1s)
        self.play(Create(balloon), FadeIn(particles), run_time=1)
        # 2. Visualize Action (1.5s)
        self.play(
            Create(arrow_action), 
            Write(text_action),
            run_time=1.5
        )
        # 3. Visualize Reaction (1.5s)
        self.play(
            Create(arrow_reaction), 
            Write(text_reaction),
            run_time=1.5
        )
        # 4. Physics in motion (3s)
        # Balloon goes Right, Air particles shoot Left
        self.play(
            balloon.animate.shift(RIGHT * 4),
            arrow_reaction.animate.shift(RIGHT * 4),
            text_reaction.animate.shift(RIGHT * 4),
            particles.animate.shift(LEFT * 4).set_opacity(0),
            FadeOut(arrow_action),
            FadeOut(text_action),
            run_time=3
        )
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
