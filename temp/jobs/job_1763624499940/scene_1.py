
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Visualize the conceptual roles", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # 1. Setup: Define the three main components
        # Query (Blue): Represents what we are looking for
        query_shape = Circle(radius=0.8, color=BLUE, fill_opacity=0.5).shift(LEFT * 4)
        query_label = Text("Query", font_size=24, color=WHITE).move_to(query_shape)
        query_group = VGroup(query_shape, query_label)
        # Key (Green): Represents the label/index we match against (Book Spine)
        key_shape = Rectangle(height=2.5, width=0.8, color=GREEN, fill_opacity=0.8).shift(RIGHT * 2)
        key_label = Text("Key", font_size=24, color=WHITE).move_to(key_shape).rotate(PI/2)
        # Value (Yellow): Represents the actual content we want (Book Content)
        value_shape = Rectangle(height=2.5, width=2.0, color=YELLOW, fill_opacity=0.5).next_to(key_shape, RIGHT, buff=0)
        value_label = Text("Value", font_size=24, color=WHITE).move_to(value_shape)
        # Group Key and Value to look like a library book
        book_group = VGroup(key_shape, key_label, value_shape, value_label)
        # 2. Animation: Introduce elements
        self.play(
            FadeIn(query_group, shift=RIGHT),
            FadeIn(book_group, shift=LEFT),
            run_time=1.5
        )
        # 3. Animation: The Search (Query compares with Key)
        # Move Query to the Key
        search_text = Text("Comparing...", font_size=20, color=BLUE).next_to(key_shape, UP)
        self.play(
            query_group.animate.next_to(key_shape, LEFT, buff=0.2),
            Write(search_text),
            run_time=1.5
        )
        # 4. Animation: The Match
        # Flash the Key RED to show a high attention score/match
        self.play(
            key_shape.animate.set_color(RED),
            Transform(search_text, Text("Match Found!", font_size=24, color=RED).next_to(key_shape, UP)),
            run_time=1.0
        )
        # 5. Animation: Retrieval (Extracting the Value)
        # The Value moves to the center, representing the output
        final_label = Text("Retrieved Content", font_size=28, color=YELLOW).shift(DOWN * 2)
        self.play(
            value_shape.animate.move_to(ORIGIN).set_opacity(1),
            value_label.animate.move_to(ORIGIN),
            FadeOut(query_group),
            FadeOut(key_shape),
            FadeOut(key_label),
            FadeOut(search_text),
            Write(final_label),
            run_time=2.0
        )
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
