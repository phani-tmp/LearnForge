
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Scene 2: Demystify the Self-At", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # 1. Setup the "Digital Filing System" components
        # Query (Blue): The search intent
        q_box = Rectangle(height=1.2, width=2.0, color=BLUE, fill_opacity=0.5)
        q_label = Text("Query", font_size=24, color=WHITE).move_to(q_box)
        query_group = VGroup(q_box, q_label).to_edge(LEFT, buff=1.5)
        # Keys (Green): The file labels
        key_box_top = Rectangle(height=1, width=1.5, color=GREEN, fill_opacity=0.5)
        key_txt_top = Text("Key A", font_size=20, color=WHITE).move_to(key_box_top)
        key_top = VGroup(key_box_top, key_txt_top)
        key_box_bot = Rectangle(height=1, width=1.5, color=GREEN, fill_opacity=0.5)
        key_txt_bot = Text("Key B", font_size=20, color=WHITE).move_to(key_box_bot)
        key_bot = VGroup(key_box_bot, key_txt_bot)
        keys_group = VGroup(key_top, key_bot).arrange(DOWN, buff=1.0).move_to(RIGHT * 1)
        # Values (Yellow): The actual data inside the files
        val_box_top = Rectangle(height=1, width=1.5, color=YELLOW, fill_opacity=0.5)
        val_txt_top = Text("Value A", font_size=20, color=WHITE).move_to(val_box_top)
        val_top = VGroup(val_box_top, val_txt_top).next_to(key_top, RIGHT, buff=0)
        val_box_bot = Rectangle(height=1, width=1.5, color=YELLOW, fill_opacity=0.5)
        val_txt_bot = Text("Value B", font_size=20, color=WHITE).move_to(val_box_bot)
        val_bot = VGroup(val_box_bot, val_txt_bot).next_to(key_bot, RIGHT, buff=0)
        values_group = VGroup(val_top, val_bot)
        # 2. Intro Animation: Show the system
        self.play(
            FadeIn(query_group, shift=RIGHT),
            Create(keys_group),
            Create(values_group),
            run_time=1.5
        )
        # 3. Comparison Phase: Draw arrows from Query to Keys
        arrow_top = Arrow(start=q_box.get_right(), end=key_box_top.get_left(), color=WHITE, buff=0.1)
        arrow_bot = Arrow(start=q_box.get_right(), end=key_box_bot.get_left(), color=WHITE, buff=0.1)
        self.play(
            Create(arrow_top), 
            Create(arrow_bot), 
            run_time=1.0
        )
        # 4. Relevance Phase: Highlight the "Match" (High Score)
        # We simulate that Query matches Key A (Top) strongly
        score_text = Text("High Relevance", font_size=18, color=RED).next_to(arrow_top, UP)
        self.play(
            arrow_top.animate.set_color(RED).set_stroke(width=8), # Strong connection
            arrow_bot.animate.set_opacity(0.2),                   # Weak connection
            key_box_top.animate.set_color(RED),                   # Key lights up
            Write(score_text),
            run_time=1.5
        )
        # 5. Retrieval Phase: Extract the Value based on the match
        # The relevant Value (Yellow) moves to the Query
        retrieved_data = val_top.copy()
        final_label = Text("Info Extracted", font_size=20, color=YELLOW).next_to(query_group, DOWN)
        self.play(
            retrieved_data.animate.move_to(query_group.get_center()),
            Transform(retrieved_data[1], Text("Context", font_size=20, color=WHITE).move_to(query_group)),
            FadeIn(final_label),
            run_time=2.0
        )
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
