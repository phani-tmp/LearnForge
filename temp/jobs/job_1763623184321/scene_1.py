
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Conceptualize the distinct rol", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # 1. Setup Visual Elements
        # Query: The "Searcher" (Blue Circle)
        query_text = Text("Query", font_size=24, color=WHITE)
        query_shape = Circle(radius=0.8, color=BLUE, fill_opacity=0.6)
        query_group = VGroup(query_shape, query_text).to_edge(LEFT, buff=1)
        # Keys: The "Library Labels" (Green Rectangles representing book spines)
        key_rects = VGroup(*[
            Rectangle(height=2, width=0.5, color=GREEN, fill_opacity=0.5) 
            for _ in range(3)
        ]).arrange(RIGHT, buff=0.5)
        key_label = Text("Keys", font_size=20, color=WHITE).next_to(key_rects, UP)
        # Value: The "Content" (Yellow Square)
        value_text = Text("Value", font_size=24, color=WHITE)
        value_shape = Square(side_length=1.5, color=YELLOW, fill_opacity=0.6)
        value_group = VGroup(value_shape, value_text).to_edge(RIGHT, buff=1)
        # 2. Animation Sequence (Total ~7 seconds)
        # Phase 1: Introduction (2s)
        self.play(
            FadeIn(query_group, shift=RIGHT),
            Create(key_rects),
            Write(key_label),
            run_time=2
        )
        # Phase 2: The Search/Match Mechanism (2s)
        # Query moves to the specific Key (The middle one)
        target_key = key_rects[1]
        match_line = Line(query_group.get_right(), target_key.get_left(), color=WHITE)
        self.play(
            Create(match_line),
            target_key.animate.set_color(RED), # Key turns RED to indicate a match
            run_time=1.5
        )
        # Phase 3: Retrieval (2s)
        # An arrow extracts the Value from the matched Key
        retrieval_arrow = Arrow(start=target_key.get_right(), end=value_group.get_left(), color=WHITE)
        self.play(
            GrowArrow(retrieval_arrow),
            FadeIn(value_group, shift=RIGHT),
            run_time=1.5
        )
        # Hold final state
        self.wait(1)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
