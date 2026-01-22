
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("SLO 6: Understanding Attention", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Setup geometric shapes for Query, Keys, and Values
        # Concept: A Query (search) matches a Key (index) to retrieve a Value (content)
        # Define Colors
        c_query = BLUE
        c_key = YELLOW
        c_value = GREEN
        # 1. Create the Query Object (Left side)
        query_box = Rectangle(width=1.5, height=0.8, fill_color=c_query, fill_opacity=0.5, stroke_color=WHITE)
        query_box.shift(LEFT * 4 + UP * 0.5)
        query_label = Text("Query", font_size=24).next_to(query_box, UP)
        query_content = Text("Q", font_size=36, color=WHITE).move_to(query_box)
        query_group = VGroup(query_box, query_label, query_content)
        # 2. Create Key-Value Pairs (Right side)
        kv_group = VGroup()
        for i in range(3):
            # Key Box
            k_box = Rectangle(width=1.5, height=0.8, fill_color=c_key, fill_opacity=0.5, stroke_color=WHITE)
            k_text = Text("K", font_size=36, color=WHITE).move_to(k_box)
            # Value Box (Attached to Key)
            v_box = Rectangle(width=2.5, height=0.8, fill_color=c_value, fill_opacity=0.5, stroke_color=WHITE)
            v_text = Text("V", font_size=36, color=WHITE).move_to(v_box)
            # Position Value next to Key
            v_box.next_to(k_box, RIGHT, buff=0.1)
            v_text.move_to(v_box)
            pair = VGroup(k_box, k_text, v_box, v_text)
            kv_group.add(pair)
        # Arrange pairs vertically
        kv_group.arrange(DOWN, buff=0.5)
        kv_group.shift(RIGHT * 2 + UP * 0.5)
        # Labels for the stack
        stack_label_k = Text("Keys", font_size=24, color=c_key).next_to(kv_group, UP, aligned_edge=LEFT)
        stack_label_v = Text("Values", font_size=24, color=c_value).next_to(kv_group, UP, aligned_edge=RIGHT)
        # 3. Animation Sequence (Total ~11s)
        # Intro: Fade in components (2.0s)
        self.play(
            FadeIn(query_group, shift=RIGHT),
            FadeIn(kv_group, shift=LEFT),
            Write(stack_label_k),
            Write(stack_label_v),
            run_time=2.0
        )
        # Action: Query scans Keys (Simulating Attention mechanism)
        # Create a ghost of the query to move
        scanner = query_box.copy().set_fill(opacity=0).set_stroke(c_query, width=4)
        # Move scanner to first key (1.5s)
        self.play(
            scanner.animate.move_to(kv_group[0][0].get_center()),
            run_time=1.5
        )
        # Move scanner to second key (Match found here) (1.5s)
        self.play(
            scanner.animate.move_to(kv_group[1][0].get_center()),
            run_time=1.5
        )
        # Highlight the match (1.0s)
        # Flash the second Key and show "High Score" text
        match_text = Text("Match", font_size=20, color=YELLOW).next_to(kv_group[1][0], LEFT)
        self.play(
            kv_group[1][0].animate.set_fill(opacity=1.0), # Key lights up
            FadeIn(match_text),
            run_time=1.0
        )
        # Extract the Value (3.0s)
        # The corresponding Value moves out to the bottom
        extracted_value = kv_group[1][2:].copy() # Copy box and text
        output_text = Text("Output", font_size=24).move_to(DOWN * 2.5)
        self.play(
            extracted_value.animate.next_to(output_text, UP),
            FadeOut(scanner),
            FadeOut(match_text),
            run_time=2.0
        )
        self.play(Write(output_text), run_time=1.0)
        # Final pause (1.0s)
        self.wait(1.032)
        
        # Dynamic Duration Hold
        # We wait for the specific audio duration passed by the engine
        self.wait(11.032)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
