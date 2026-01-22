
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Explain the Self-Attention mec", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # 1. Setup the vectors (Shapes and Text only, no LaTeX)
        # Query (Blue), Key (Green), Value (Yellow)
        query_box = Rectangle(width=2, height=1, color=BLUE, fill_opacity=0.5)
        query_label = Text("Query", font_size=24, color=WHITE).move_to(query_box)
        query_group = VGroup(query_box, query_label).shift(LEFT * 3.5)
        key_box = Rectangle(width=2, height=1, color=GREEN, fill_opacity=0.5)
        key_label = Text("Key", font_size=24, color=WHITE).move_to(key_box)
        key_group = VGroup(key_box, key_label).shift(RIGHT * 0.5)
        val_box = Rectangle(width=2, height=1, color=YELLOW, fill_opacity=0.5)
        val_label = Text("Value", font_size=24, color=WHITE).move_to(val_box)
        val_group = VGroup(val_box, val_label).next_to(key_group, DOWN, buff=0.2)
        # 2. Introduce the components (Animation time: 1.5s)
        self.play(
            Create(query_group),
            Create(key_group),
            FadeIn(val_group),
            run_time=1.5
        )
        # 3. The "Attention" Mechanism: Query seeks Key (Animation time: 1.5s)
        # Move Query next to Key to represent comparison
        self.play(
            query_group.animate.next_to(key_group, LEFT, buff=0.5),
            run_time=1.5
        )
        # 4. Calculate Score (Animation time: 2s)
        # Create arrows pointing up to a Score result
        score_text = Text("Relevance Score", font_size=28, color=RED).next_to(key_group, UP, buff=1.5).shift(LEFT * 1.25)
        arrow_q = Arrow(start=query_group.get_top(), end=score_text.get_bottom(), color=WHITE, buff=0.1)
        arrow_k = Arrow(start=key_group.get_top(), end=score_text.get_bottom(), color=WHITE, buff=0.1)
        self.play(
            Create(arrow_q),
            Create(arrow_k),
            Write(score_text),
            run_time=2
        )
        # 5. Final Context (Animation time: 1.5s)
        # Explain that Query matching Key produces the Score
        explanation = Text("Query matches Key", font_size=32, color=WHITE).to_edge(DOWN)
        self.play(Write(explanation), run_time=1.5)
        self.wait(0.5)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
