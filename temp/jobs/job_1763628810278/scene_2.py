
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Scene 2: Illustrate the mechan", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Setup: Define the actors (Query, Key, Value)
        # Query is the "search term" (Blue)
        query_box = Rectangle(width=2.0, height=1.0, color=BLUE, fill_opacity=0.5).to_edge(LEFT, buff=1.5)
        query_text = Text("Query", font_size=28, color=WHITE).move_to(query_box)
        query_group = VGroup(query_box, query_text)
        # Key is the "database label" (Green)
        key_circle = Circle(radius=0.6, color=GREEN, fill_opacity=0.5).shift(RIGHT * 2 + UP * 1.5)
        key_text = Text("Key", font_size=28, color=WHITE).move_to(key_circle)
        key_group = VGroup(key_circle, key_text)
        # Value is the "actual content" (Yellow) linked to the Key
        val_square = Square(side_length=1.2, color=YELLOW, fill_opacity=0.5).next_to(key_group, DOWN, buff=0.8)
        val_text = Text("Value", font_size=28, color=WHITE).move_to(val_square)
        val_group = VGroup(val_square, val_text)
        # Visual link between Key and Value (The Database Entry)
        db_link = Line(key_circle.get_bottom(), val_square.get_top(), color=WHITE)
        # Animation 1: Introduce the system (1.5s)
        self.play(
            FadeIn(query_group, shift=RIGHT),
            FadeIn(key_group, shift=LEFT),
            FadeIn(val_group, shift=LEFT),
            Create(db_link),
            run_time=1.5
        )
        # Animation 2: Calculate Attention Score (Query compares with Key) (2.0s)
        # An arrow connects Query to Key to check similarity
        check_arrow = Arrow(start=query_box.get_right(), end=key_circle.get_left(), color=RED, buff=0.2)
        score_text = Text("High Match", font_size=24, color=RED).next_to(check_arrow, UP, buff=0.1)
        self.play(GrowArrow(check_arrow), run_time=1.0)
        self.play(Write(score_text), key_group.animate.set_stroke(width=8), run_time=1.0)
        # Animation 3: Retrieve the Value (2.5s)
        # Because the score is high, the Value is retrieved
        retrieve_arrow = Arrow(start=val_square.get_left(), end=query_box.get_bottom() + DOWN, color=YELLOW, path_arc=1.0)
        output_text = Text("Output", font_size=24, color=YELLOW).next_to(retrieve_arrow.get_end(), DOWN)
        # The value flows to the output
        extracted_value = val_group.copy()
        self.play(
            Create(retrieve_arrow),
            extracted_value.animate.move_to(retrieve_arrow.get_end()),
            Write(output_text),
            run_time=2.0
        )
        self.wait(1)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
