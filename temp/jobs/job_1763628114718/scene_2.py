
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Scene 2: Deconstruct the Self-", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # 1. Setup the main vector representations using Rectangles and Text
        # Query (Blue), Key (Green), Value (Yellow)
        query_rect = Rectangle(height=1.5, width=1.2, color=BLUE)
        query_text = Text("Query", font_size=24, color=BLUE).move_to(query_rect)
        query_group = VGroup(query_rect, query_text).shift(LEFT * 4)
        key_rect = Rectangle(height=1.5, width=1.2, color=GREEN)
        key_text = Text("Key", font_size=24, color=GREEN).move_to(key_rect)
        key_group = VGroup(key_rect, key_text) # Center
        val_rect = Rectangle(height=1.5, width=1.2, color=YELLOW)
        val_text = Text("Value", font_size=24, color=YELLOW).move_to(val_rect)
        val_group = VGroup(val_rect, val_text).shift(RIGHT * 4)
        # 2. Introduce the components
        self.play(
            FadeIn(query_group),
            FadeIn(key_group),
            FadeIn(val_group),
            run_time=1.5
        )
        # 3. Animate the interaction (Dot Product analogy)
        # Query moves to Key to "check" for relevance
        self.play(
            query_group.animate.next_to(key_group, LEFT, buff=0.5),
            run_time=1.5
        )
        # 4. Visualize the calculation of the score
        # A line connects them, generating the score
        connection = Line(query_rect.get_right(), key_rect.get_left(), color=WHITE)
        score_label = Text("Relevance Score", font_size=28, color=RED).next_to(connection, UP)
        self.play(
            Create(connection),
            Write(score_label),
            run_time=1.5
        )
        # 5. Demonstrate the effect on the Value vector
        # An arrow points from the score to the Value, and Value highlights/scales
        transfer_arrow = Arrow(start=score_label.get_right(), end=val_rect.get_top(), color=WHITE)
        self.play(
            Create(transfer_arrow),
            val_group.animate.scale(1.2).set_color(RED), # Value reacts to the score
            run_time=1.5
        )
        self.wait(1)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
