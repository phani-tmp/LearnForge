
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Scene 1: Visualize the concept", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # 1. Setup Objects representing Query, Keys, and Structure
        # The Query (The user searching)
        query_circle = Circle(radius=0.8, color=BLUE, fill_opacity=0.2).shift(LEFT * 4.5)
        query_text = Text("Query:\nHistory", font_size=24, color=WHITE).move_to(query_circle)
        query_group = VGroup(query_circle, query_text)
        # The Keys (The Library Catalog)
        key_box_1 = Rectangle(width=2.5, height=1, color=WHITE).shift(UP * 1.5)
        key_text_1 = Text("Math", font_size=24, color=WHITE).move_to(key_box_1)
        key_box_2 = Rectangle(width=2.5, height=1, color=WHITE)
        key_text_2 = Text("History", font_size=24, color=WHITE).move_to(key_box_2)
        key_box_3 = Rectangle(width=2.5, height=1, color=WHITE).shift(DOWN * 1.5)
        key_text_3 = Text("Science", font_size=24, color=WHITE).move_to(key_box_3)
        catalog_label = Text("Catalog Keys", font_size=28, color=YELLOW).next_to(key_box_1, UP)
        # Grouping for easier handling
        keys_group = VGroup(key_box_1, key_text_1, key_box_2, key_text_2, key_box_3, key_text_3)
        # 2. Animation: Introduction (1.5s)
        self.play(
            FadeIn(query_group),
            Create(keys_group),
            Write(catalog_label),
            run_time=1.5
        )
        # 3. Animation: Scanning Process (2.5s)
        # Move Query to first Key (Mismatch)
        self.play(query_group.animate.next_to(key_box_1, LEFT), run_time=0.8)
        self.play(key_box_1.animate.set_stroke(RED), run_time=0.4)
        # Move Query to second Key (Match)
        self.play(query_group.animate.next_to(key_box_2, LEFT), run_time=0.8)
        self.play(
            key_box_2.animate.set_stroke(GREEN, width=8).set_fill(GREEN, opacity=0.2),
            run_time=0.5
        )
        # 4. Animation: Retrieve Value (2s)
        # Arrow pointing to the Content (Value)
        retrieval_arrow = Arrow(start=key_box_2.get_right(), end=key_box_2.get_right() + RIGHT * 2, color=GREEN)
        value_box = Square(side_length=1.5, color=GREEN, fill_opacity=0.2).next_to(retrieval_arrow, RIGHT)
        value_text = Text("Value:\nBook\nContent", font_size=20, color=WHITE).move_to(value_box)
        self.play(
            GrowArrow(retrieval_arrow),
            FadeIn(value_box),
            Write(value_text),
            run_time=1.5
        )
        self.wait(0.5)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
