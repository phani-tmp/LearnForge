
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Students will distinguish betw", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Setup Scene
        # 1. Left Side: Forces on the SAME object (Net Force concept)
        obj_same = Square(side_length=1.5, color=BLUE, fill_opacity=0.5).shift(LEFT * 3.5)
        label_same = Text("Forces on SAME Object", font_size=24, color=BLUE).next_to(obj_same, UP, buff=1)
        # Two forces acting on the single square
        arrow_push = Arrow(start=LEFT * 6, end=LEFT * 4.25, color=RED, buff=0)
        arrow_pull = Arrow(start=LEFT * 2.75, end=LEFT * 1, color=RED, buff=0) # Pulling force shown as tension away
        # 2. Right Side: Forces on DIFFERENT objects (Interaction Pair concept)
        obj_a = Circle(radius=0.6, color=GREEN, fill_opacity=0.5).shift(RIGHT * 2)
        obj_b = Circle(radius=0.6, color=YELLOW, fill_opacity=0.5).shift(RIGHT * 4)
        label_diff = Text("Forces on DIFFERENT Objects", font_size=24, color=GREEN).next_to(obj_a, UP, buff=1).shift(RIGHT)
        # Forces acting on separate objects (Action-Reaction style)
        # Force acting on Green Ball
        arrow_on_a = Arrow(start=RIGHT * 3, end=RIGHT * 2.6, color=WHITE, buff=0)
        # Force acting on Yellow Ball
        arrow_on_b = Arrow(start=RIGHT * 3, end=RIGHT * 3.4, color=WHITE, buff=0)
        # Animation Sequence (Total ~7 seconds)
        # Phase 1: Introduce Objects (2s)
        self.play(
            Write(label_same),
            Write(label_diff),
            FadeIn(obj_same),
            FadeIn(obj_a),
            FadeIn(obj_b),
            run_time=2
        )
        # Phase 2: Show Forces acting on the SAME object (2s)
        self.play(
            GrowArrow(arrow_push),
            GrowArrow(arrow_pull),
            run_time=1.5
        )
        self.wait(0.5)
        # Phase 3: Show Forces acting on DIFFERENT objects (2s)
        self.play(
            GrowArrow(arrow_on_a),
            GrowArrow(arrow_on_b),
            run_time=1.5
        )
        # Phase 4: Resulting Motion (1.5s)
        # Left: Object moves right (net force)
        # Right: Objects move apart
        self.play(
            obj_same.animate.shift(RIGHT * 0.5),
            arrow_push.animate.shift(RIGHT * 0.5),
            arrow_pull.animate.shift(RIGHT * 0.5),
            obj_a.animate.shift(LEFT * 0.3),
            arrow_on_a.animate.shift(LEFT * 0.3),
            obj_b.animate.shift(RIGHT * 0.3),
            arrow_on_b.animate.shift(RIGHT * 0.3),
            run_time=1.5
        )
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
