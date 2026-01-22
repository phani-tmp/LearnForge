
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Deconstruct the Query, Key, an", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # 1. Setup Text and Query Object
        title = Text("KQV: Database Retrieval Analogy", font_size=36).to_edge(UP)
        query_lbl = Text("Query", color=BLUE, font_size=24).shift(LEFT * 4 + UP)
        query_obj = Circle(radius=0.6, color=BLUE, fill_opacity=0.2).next_to(query_lbl, DOWN)
        query_content = Text("?", color=WHITE).move_to(query_obj)
        # 2. Setup Database (Keys and Values)
        # Non-matching Row (Red Key, White Value)
        key_bad = Square(side_length=1.0, color=RED).shift(RIGHT * 1 + UP * 1.2)
        val_bad = Rectangle(width=2.0, height=1.0, color=WHITE).next_to(key_bad, RIGHT, buff=0)
        key_txt_bad = Text("Key", font_size=20, color=RED).move_to(key_bad)
        val_txt_bad = Text("Value", font_size=20, color=WHITE).move_to(val_bad)
        # Matching Row (Green Key, Yellow Value)
        key_good = Square(side_length=1.0, color=GREEN).shift(RIGHT * 1 + DOWN * 1.2)
        val_good = Rectangle(width=2.0, height=1.0, color=YELLOW, fill_opacity=0.2).next_to(key_good, RIGHT, buff=0)
        key_txt_good = Text("Key", font_size=20, color=GREEN).move_to(key_good)
        val_txt_good = Text("Value", font_size=20, color=YELLOW).move_to(val_good)
        # Grouping for animation
        db_group = VGroup(key_bad, val_bad, key_txt_bad, val_txt_bad, 
                          key_good, val_good, key_txt_good, val_txt_good)
        # ANIMATION START (Total ~7s)
        # Phase 1: Introduce Components (2s)
        self.play(
            Write(title),
            FadeIn(query_lbl, query_obj, query_content),
            Create(db_group),
            run_time=2
        )
        # Phase 2: Match Query to Key (2s)
        # Draw arrow from Query to the matching Green Key
        match_arrow = Arrow(start=query_obj.get_right(), end=key_good.get_left(), color=BLUE)
        match_text = Text("Match!", color=GREEN, font_size=24).next_to(match_arrow, UP)
        self.play(
            GrowArrow(match_arrow),
            Write(match_text),
            query_obj.animate.set_fill(GREEN, opacity=0.5), # Query turns green on match
            run_time=2
        )
        # Phase 3: Retrieve Value (2s)
        # Emphasize the connection between Key and Value, then extract Value
        self.play(
            FadeOut(match_text),
            key_good.animate.set_fill(GREEN, opacity=1),
            val_good.animate.set_fill(YELLOW, opacity=0.8).scale(1.1), # Highlight Value
            run_time=1.5
        )
        # Final visual cue of retrieval
        retrieval_line = Line(key_good.get_center(), val_good.get_center(), color=WHITE)
        self.play(Create(retrieval_line), run_time=0.5)
        self.wait(1)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
