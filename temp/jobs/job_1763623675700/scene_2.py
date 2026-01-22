
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Demonstrate the calculation of", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Setup Query (Blue) - The word "Bank" looking for context
        query_box = Square(side_length=2, color=BLUE).shift(RIGHT * 2.5)
        query_label = Text("Query", color=BLUE, font_size=24).next_to(query_box, UP)
        query_word = Text("Bank", color=WHITE, font_size=36).move_to(query_box)
        query_group = VGroup(query_box, query_label, query_word)
        # Setup Key (Green) - The word "River" being checked
        key_box = Square(side_length=2, color=GREEN).shift(LEFT * 2.5)
        key_label = Text("Key", color=GREEN, font_size=24).next_to(key_box, UP)
        key_word = Text("River", color=WHITE, font_size=36).move_to(key_box)
        key_group = VGroup(key_box, key_label, key_word)
        # Animation 1: Introduce the words (1.5s)
        self.play(Create(query_group), Create(key_group), run_time=1.5)
        # Animation 2: Calculate Attention Score (2.0s)
        # An arrow connects Query to Key to check for similarity
        check_arrow = Arrow(start=query_box.get_left(), end=key_box.get_right(), color=WHITE)
        score_label = Text("Score: High", color=RED, font_size=28).next_to(check_arrow, UP)
        self.play(GrowArrow(check_arrow), run_time=1.0)
        self.play(Write(score_label), run_time=1.0)
        # Setup Value (Yellow) - The meaning "Water" associated with "River"
        val_box = Square(side_length=2, color=YELLOW).move_to(key_box.get_center())
        val_label = Text("Value", color=YELLOW, font_size=24).next_to(val_box, DOWN)
        val_word = Text("Water", color=WHITE, font_size=36).move_to(val_box)
        val_group = VGroup(val_box, val_label, val_word)
        # Animation 3: Retrieve Value based on Score (2.5s)
        # Key transforms to Value, then Value flows to Query
        self.play(
            Transform(key_group, val_group),
            FadeOut(check_arrow),
            FadeOut(score_label),
            run_time=1.0
        )
        # The Value moves into the Query (Attention mechanism complete)
        self.play(
            key_group.animate.move_to(query_box.get_center()).scale(0.5).shift(DOWN*0.5),
            query_word.animate.shift(UP*0.5),
            run_time=1.5
        )
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
