
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Scene 2: Demonstrate that acti", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Create objects
        # 1. The Tennis Racket
        racket_handle = Rectangle(width=2.5, height=0.2, color=WHITE, fill_opacity=1)
        racket_handle.shift(LEFT * 3.5)
        racket_head = Circle(radius=1.2, color=BLUE, stroke_width=6)
        racket_head.next_to(racket_handle, RIGHT, buff=-0.1)
        # Simple grid for strings using Lines
        strings = VGroup()
        for i in range(-3, 4):
            # Vertical strings
            strings.add(Line(start=racket_head.get_center() + UP + RIGHT*i*0.3, 
                             end=racket_head.get_center() + DOWN + RIGHT*i*0.3, color=WHITE, stroke_width=1))
            # Horizontal strings
            strings.add(Line(start=racket_head.get_center() + LEFT + UP*i*0.3, 
                             end=racket_head.get_center() + RIGHT + UP*i*0.3, color=WHITE, stroke_width=1))
        racket = VGroup(racket_handle, racket_head, strings)
        # 2. The Tennis Ball
        ball = Circle(radius=0.3, color=YELLOW, fill_opacity=1)
        ball.shift(RIGHT * 3)
        # Add elements to scene
        self.add(racket, ball)
        # Animation 1: Approach (Slow motion setup)
        self.play(
            racket.animate.shift(RIGHT * 2),
            ball.animate.shift(LEFT * 2.6),
            run_time=1.5,
            rate_func=linear
        )
        # Animation 2: Impact & Deformation
        # Define deformed states
        # Ball squishes (scales on x-axis)
        deformed_ball = ball.copy()
        deformed_ball.stretch(0.4, 0) # Squish horizontally
        deformed_ball.move_to(racket_head.get_right() + LEFT*0.2) # Stick to strings
        # Racket vibrates/recoils slightly
        recoil_racket = racket.copy()
        recoil_racket.shift(LEFT * 0.2)
        self.play(
            Transform(ball, deformed_ball),
            Transform(racket, recoil_racket),
            run_time=0.5
        )
        # Animation 3: Action/Reaction Arrows acting on DIFFERENT objects
        # Force on Ball (Action)
        arrow_action = Arrow(start=racket_head.get_right()+LEFT, end=racket_head.get_right()+RIGHT, color=RED, buff=0)
        label_action = Text("Force on Ball", color=RED, font_size=24).next_to(arrow_action, UP)
        # Force on Racket (Reaction)
        arrow_reaction = Arrow(start=ball.get_center(), end=ball.get_center()+LEFT*2, color=RED, buff=0)
        label_reaction = Text("Force on Racket", color=RED, font_size=24).next_to(arrow_reaction, DOWN)
        # Highlight text
        explanation = Text("Forces act on DIFFERENT objects", color=WHITE, font_size=32)
        explanation.to_edge(UP)
        self.play(Create(arrow_action), Write(label_action))
        self.play(Create(arrow_reaction), Write(label_reaction))
        self.play(Write(explanation))
        self.wait(2)
        # Animation 4: Release and Recoil
        self.play(
            FadeOut(arrow_action), FadeOut(label_action),
            FadeOut(arrow_reaction), FadeOut(label_reaction),
            FadeOut(explanation),
            # Ball unsquishes and flies right
            ball.animate.stretch(2.5, 0).shift(RIGHT * 5),
            # Racket recoils left
            racket.animate.shift(LEFT * 0.5),
            run_time=1.5
        )
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
