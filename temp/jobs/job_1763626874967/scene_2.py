
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Scene 2: Visualize the Self-At", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Setup: Query (Red), Key (Green), Value (Blue)
        # Query represents the search intent
        query_box = Rectangle(height=1.2, width=2, color=RED, fill_opacity=0.6)
        query_label = Text("Query", font_size=24, color=WHITE)
        query = VGroup(query_box, query_label).to_edge(LEFT, buff=1)
        # Database: A Key-Value pair
        # Key represents the index/tag
        key_box = Rectangle(height=1.2, width=1.5, color=GREEN, fill_opacity=0.6)
        key_label = Text("Key", font_size=24, color=WHITE)
        key_group = VGroup(key_box, key_label)
        # Value represents the content
        val_box = Rectangle(height=1.2, width=1.5, color=BLUE, fill_opacity=0.6)
        val_label = Text("Value", font_size=24, color=WHITE)
        val_group = VGroup(val_box, val_label)
        # Arrange Database elements
        db_group = VGroup(key_group, val_group).arrange(RIGHT, buff=1).to_edge(RIGHT, buff=1)
        # Connectors
        search_arrow = Arrow(start=query.get_right(), end=key_group.get_left(), color=WHITE, buff=0.2)
        match_text = Text("Match Found!", font_size=20, color=YELLOW).next_to(search_arrow, UP)
        retrieve_arrow = Arrow(start=key_group.get_right(), end=val_group.get_left(), color=YELLOW, buff=0.1)
        # Animation Sequence (approx 7 seconds)
        # 1. Introduce the elements
        self.play(
            FadeIn(query, shift=RIGHT),
            FadeIn(db_group, shift=LEFT),
            run_time=1.5
        )
        # 2. The Query "searches" for the Key
        self.play(GrowArrow(search_arrow), run_time=1)
        # 3. A match is determined (Attention Weight)
        self.play(
            Write(match_text),
            key_box.animate.set_color(YELLOW), # Key highlights (Weight)
            run_time=1.5
        )
        # 4. The match triggers the retrieval of the Value
        self.play(
            GrowArrow(retrieve_arrow),
            val_box.animate.set_fill(opacity=1.0).scale(1.1), # Value is emphasized
            run_time=1.5
        )
        # 5. Final hold to show the flow: Query -> Key -> Value
        self.wait(1.5)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
