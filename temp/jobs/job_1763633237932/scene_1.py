
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Scene 1: Visualize the concept", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Create Astronaut A (Left - Blue)
        head_a = Circle(radius=0.3, color=WHITE, fill_opacity=1)
        body_a = Square(side_length=0.8, color=BLUE, fill_opacity=1)
        body_a.next_to(head_a, DOWN, buff=0)
        astro_a = VGroup(head_a, body_a).move_to(LEFT * 0.45)
        # Create Astronaut B (Right - Green)
        head_b = Circle(radius=0.3, color=WHITE, fill_opacity=1)
        body_b = Square(side_length=0.8, color=GREEN, fill_opacity=1)
        body_b.next_to(head_b, DOWN, buff=0)
        astro_b = VGroup(head_b, body_b).move_to(RIGHT * 0.45)
        # Labels
        label_a = Text("A", font_size=24, color=WHITE).move_to(body_a.get_center())
        label_b = Text("B", font_size=24, color=WHITE).move_to(body_b.get_center())
        # Grouping for easier animation
        group_a = VGroup(astro_a, label_a)
        group_b = VGroup(astro_b, label_b)
        # Force Arrows (Red)
        arrow_left = Arrow(start=ORIGIN, end=LEFT * 1.5, color=RED, buff=0.1).shift(DOWN * 0.2)
        arrow_right = Arrow(start=ORIGIN, end=RIGHT * 1.5, color=RED, buff=0.1).shift(DOWN * 0.2)
        # Explanatory Text
        title_text = Text("Mutual Force Pairs", font_size=36, color=YELLOW).to_edge(UP)
        action_text = Text("Pushing Away", font_size=28, color=RED).next_to(title_text, DOWN)
        result_text = Text("Drifting at Equal Speed", font_size=28, color=WHITE).next_to(title_text, DOWN)
        # Animation Sequence
        # 1. Setup Scene (1 sec)
        self.add(title_text)
        self.play(FadeIn(group_a), FadeIn(group_b), run_time=1)
        # 2. The Push (2 sec)
        self.play(
            Create(arrow_left),
            Create(arrow_right),
            Write(action_text),
            run_time=1
        )
        self.wait(1)
        # 3. The Drift (3 sec)
        # Move astronauts apart while keeping arrows attached momentarily, then fading arrows
        self.play(
            FadeOut(action_text),
            FadeIn(result_text),
            FadeOut(arrow_left),
            FadeOut(arrow_right),
            group_a.animate.shift(LEFT * 3),
            group_b.animate.shift(RIGHT * 3),
            run_time=3,
            rate_func=linear
        )
        self.wait(1)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
