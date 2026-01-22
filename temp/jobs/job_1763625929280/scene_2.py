
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Scene 2: Deconstruct the Query", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # 1. Setup Objects
        # Query Vector (Left)
        q_box = Square(side_length=1.5, color=BLUE, fill_opacity=0.5)
        q_box.to_edge(LEFT, buff=1.5)
        q_text = Text("Query", font_size=24, color=WHITE).move_to(q_box)
        q_group = VGroup(q_box, q_text)
        # Key and Value Vectors (Right - Library Shelf)
        keys = VGroup()
        values = VGroup()
        rows = VGroup()
        for i in range(3):
            # Create Key (Green)
            k = Rectangle(height=1.0, width=1.5, color=GREEN, fill_opacity=0.5)
            k_label = Text("Key", font_size=20, color=WHITE).move_to(k)
            k_group = VGroup(k, k_label)
            # Create Value (Red)
            v = Rectangle(height=1.0, width=1.5, color=RED, fill_opacity=0.5)
            v_label = Text("Value", font_size=20, color=WHITE).move_to(v)
            v_group = VGroup(v, v_label)
            # Pair them
            pair = VGroup(k_group, v_group).arrange(RIGHT, buff=0.5)
            keys.add(k_group)
            values.add(v_group)
            rows.add(pair)
        rows.arrange(DOWN, buff=0.5).to_edge(RIGHT, buff=1.5)
        # Headers
        h_key = Text("Keys", font_size=24, color=GREEN).next_to(keys, UP)
        h_val = Text("Values", font_size=24, color=RED).next_to(values, UP)
        # 2. Animation Sequence (Total approx 7s)
        # Intro: Show the system (1.5s)
        self.play(
            FadeIn(q_group, shift=RIGHT),
            FadeIn(rows, shift=LEFT),
            Write(h_key),
            Write(h_val),
            run_time=1.5
        )
        # Step 1: Query scans Keys (2.5s)
        # Arrow to top key (No match)
        arrow = Arrow(start=q_box.get_right(), end=keys[0].get_left(), color=WHITE, buff=0.2)
        self.play(Create(arrow), run_time=0.5)
        self.wait(0.5)
        # Move arrow to middle key (Target Match)
        arrow_target = Arrow(start=q_box.get_right(), end=keys[1].get_left(), color=YELLOW, buff=0.2)
        self.play(Transform(arrow, arrow_target), run_time=0.8)
        # Step 2: Identify Match (1.5s)
        # Highlight the matching Key
        score_text = Text("High Score", font_size=20, color=YELLOW).next_to(arrow, UP)
        self.play(
            keys[1][0].animate.set_color(YELLOW), # Change box color
            Write(score_text),
            run_time=1.0
        )
        # Step 3: Retrieve Value (1.5s)
        # The relevance flows to the Value
        self.play(
            values[1][0].animate.set_color(YELLOW).set_fill(opacity=0.8), # Highlight Value
            values[1].animate.scale(1.1), # Pop effect
            run_time=1.0
        )
        self.wait(0.5)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
