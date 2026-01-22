
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Scene 1: Conceptualize the Que", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Setup: Input Token (The User)
        input_token = Circle(radius=0.8, color=BLUE, fill_opacity=0.2).shift(LEFT * 4)
        token_label = Text("Input", font_size=24, color=BLUE).move_to(input_token)
        # Setup: The Library Shelves (Keys) representing Context
        # Shelf 1 (Irrelevant)
        shelf_top = Rectangle(width=2.5, height=1, color=GREEN).shift(RIGHT * 3 + UP * 1.5)
        key_top = Text("Key: Cooking", font_size=20, color=GREEN).move_to(shelf_top)
        # Shelf 2 (Relevant)
        shelf_bot = Rectangle(width=2.5, height=1, color=GREEN).shift(RIGHT * 3 + DOWN * 1.5)
        key_bot = Text("Key: Physics", font_size=20, color=GREEN).move_to(shelf_bot)
        # Setup: The Query Vector (The Search Tool)
        query_box = Rectangle(width=1.8, height=0.8, color=YELLOW, fill_opacity=0.8)
        query_text = Text("Query: Gravity?", font_size=18, color=BLACK).move_to(query_box)
        query_group = VGroup(query_box, query_text).move_to(input_token)
        # Setup: The Value Vector (The Information)
        value_box = Rectangle(width=1.8, height=0.8, color=RED, fill_opacity=0.8)
        value_text = Text("Value: Newton", font_size=18, color=WHITE).move_to(value_box)
        value_group = VGroup(value_box, value_text).move_to(shelf_bot)
        # Animation 1: Introduce Token and Library (2s)
        self.play(
            Create(input_token), Write(token_label),
            Create(shelf_top), Write(key_top),
            Create(shelf_bot), Write(key_bot),
            run_time=2
        )
        # Animation 2: Token sends Query to match the relevant Key (2s)
        self.play(
            FadeIn(query_group),
            query_group.animate.next_to(shelf_bot, LEFT),
            run_time=2
        )
        # Animation 3: Match confirmed, retrieve Value (2s)
        self.play(
            FadeOut(query_group),
            FadeIn(value_group),
            run_time=0.5
        )
        self.play(
            value_group.animate.move_to(input_token),
            run_time=1.5
        )
        # Animation 4: Context Absorbed (1s)
        self.play(
            FadeOut(value_group),
            input_token.animate.set_fill(RED, opacity=0.5),
            token_label.animate.set_color(WHITE),
            run_time=1
        )
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
