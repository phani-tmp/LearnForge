
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Differentiate between balanced", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Setup: Split screen logic
        divider = Line(UP * 3.5, DOWN * 3.5, color=WHITE)
        # --- LEFT SIDE: Balanced Forces (One Object) ---
        # A single object receiving forces
        box = Square(side_length=2, color=BLUE, fill_opacity=0.5).shift(LEFT * 3.5)
        # Two equal forces acting ON the same object (pushing in)
        force_left = Arrow(start=LEFT * 5.5, end=LEFT * 4.5, color=RED)
        force_right = Arrow(start=LEFT * 1.5, end=LEFT * 2.5, color=RED)
        # Labels for Left Side
        title_balanced = Text("Balanced Forces", font_size=32, color=WHITE).next_to(box, UP, buff=1)
        desc_one_obj = Text("Acts on 1 Object", font_size=24, color=YELLOW).next_to(box, DOWN, buff=0.5)
        # --- RIGHT SIDE: Action-Reaction (Two Objects) ---
        # Two interacting objects
        ball_a = Circle(radius=0.8, color=GREEN, fill_opacity=0.5).shift(RIGHT * 2)
        ball_b = Circle(radius=0.8, color=BLUE, fill_opacity=0.5).next_to(ball_a, RIGHT, buff=0)
        # Forces acting ON DIFFERENT objects (Newton's 3rd Law)
        # Force on Ball A pointing Left
        force_on_a = Arrow(start=ball_a.get_center(), end=ball_a.get_center() + LEFT * 1.5, color=RED)
        # Force on Ball B pointing Right
        force_on_b = Arrow(start=ball_b.get_center(), end=ball_b.get_center() + RIGHT * 1.5, color=RED)
        # Labels for Right Side
        title_action = Text("Action-Reaction", font_size=32, color=WHITE).next_to(ball_a, UP, buff=1).shift(RIGHT * 0.8)
        desc_two_obj = Text("Acts on 2 Objects", font_size=24, color=YELLOW).next_to(ball_a, DOWN, buff=0.5).shift(RIGHT * 0.8)
        # --- ANIMATION SEQUENCE (approx 7-8 seconds) ---
        # 1. Setup Scene (0.5s)
        self.play(Create(divider), run_time=0.5)
        # 2. Introduce Objects (1.0s)
        self.play(
            FadeIn(box), 
            FadeIn(ball_a), 
            FadeIn(ball_b), 
            run_time=1.0
        )
        # 3. Show Forces (1.5s) - The core physics visualization
        self.play(
            Create(force_left), Create(force_right), # Forces acting on the box
            Create(force_on_a), Create(force_on_b),  # Forces acting on each ball
            run_time=1.5
        )
        # 4. Label the Concepts (1.5s)
        self.play(
            Write(title_balanced), 
            Write(title_action), 
            run_time=1.5
        )
        # 5. Highlight the Difference (1.5s)
        self.play(
            Write(desc_one_obj), 
            Write(desc_two_obj), 
            run_time=1.5
        )
        # 6. Hold (1.0s)
        self.wait(1.0)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
