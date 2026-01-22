
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Deconstruct the Self-Attention", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Setup visuals for Query (Left) and Database of Key-Value pairs (Right)
        query = VGroup(
            Rectangle(height=1, width=1.5, color=YELLOW, fill_opacity=0.5),
            Text("Query", font_size=24)
        ).arrange(ORIGIN, z_index=1).to_edge(LEFT, buff=1)
        database = VGroup()
        for i in range(3):
            key_obj = VGroup(Rectangle(height=0.8, width=1.2, color=BLUE, fill_opacity=0.5), Text("Key", font_size=20)).arrange(ORIGIN)
            val_obj = VGroup(Rectangle(height=0.8, width=1.2, color=GREEN, fill_opacity=0.5), Text("Value", font_size=20)).arrange(ORIGIN)
            database.add(VGroup(key_obj, val_obj).arrange(RIGHT, buff=0.2))
        database.arrange(DOWN, buff=0.4).to_edge(RIGHT, buff=1)
        # 1. Intro: Show the Search (Query) and the Memory (Keys -> Values)
        self.play(
            FadeIn(query, shift=RIGHT),
            FadeIn(database, shift=LEFT),
            run_time=1.5
        )
        # 2. Attention Mechanism: Query seeks matching Key
        # Draw lines representing dot products/similarity scores
        connections = VGroup(*[
            Line(query.get_right(), row[0].get_left(), color=GRAY, stroke_width=2)
            for row in database
        ])
        self.play(Create(connections), run_time=1.0)
        # 3. The Match: Highlight the best fit (e.g., middle row)
        match_index = 1
        target_row = database[match_index]
        target_connection = connections[match_index]
        self.play(
            target_connection.animate.set_color(YELLOW).set_stroke(width=8),
            connections[:match_index].animate.set_opacity(0.1),
            connections[match_index+1:].animate.set_opacity(0.1),
            Indicate(target_row[0], color=YELLOW, scale_factor=1.2), # Flash the Key
            run_time=1.5
        )
        # 4. Retrieval: Extract the corresponding Value
        retrieved_value = target_row[1].copy()
        result_lbl = Text("Weighted Sum", font_size=20).next_to(retrieved_value, DOWN, buff=0.5)
        self.play(
            retrieved_value.animate.move_to(DOWN * 2.5),
            FadeIn(result_lbl, shift=UP),
            run_time=2.0
        )
        self.wait(1)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
