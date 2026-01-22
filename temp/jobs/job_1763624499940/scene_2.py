
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Demonstrate the computation of", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Setup: Query (Blue) and Keys (Green)
        q_label = Text("Query", font_size=24, color=BLUE).to_edge(LEFT, buff=1).shift(UP)
        query = VGroup(*[Square(side_length=0.6, fill_opacity=0.8, color=BLUE) for _ in range(3)]).arrange(DOWN, buff=0.05).next_to(q_label, DOWN)
        k_label = Text("Keys", font_size=24, color=GREEN).next_to(q_label, RIGHT, buff=3)
        keys = VGroup()
        for _ in range(3):
            k = VGroup(*[Square(side_length=0.6, fill_opacity=0.8, color=GREEN) for _ in range(3)]).arrange(DOWN, buff=0.05)
            keys.add(k)
        keys.arrange(RIGHT, buff=0.8).next_to(k_label, DOWN)
        self.play(Write(q_label), Create(query), Write(k_label), Create(keys), run_time=1.5)
        # Step 1: Dot Product Similarity (Yellow)
        op_text = Text("Dot Product Similarity", font_size=32, color=YELLOW).to_edge(UP)
        arrows = VGroup()
        for k in keys:
            arrows.add(Arrow(start=query.get_right(), end=k.get_left(), color=YELLOW, buff=0.2))
        # Raw scores (simulated values)
        raw_values = ["8.0", "2.0", "5.0"]
        raw_scores = VGroup()
        for i, k in enumerate(keys):
            box = Square(side_length=0.8, color=YELLOW, fill_opacity=0.3)
            num = Text(raw_values[i], font_size=20, color=WHITE).move_to(box)
            group = VGroup(box, num).next_to(k, DOWN, buff=0.5)
            raw_scores.add(group)
        self.play(FadeIn(op_text), Create(arrows), run_time=1.0)
        self.play(FadeIn(raw_scores, shift=DOWN), run_time=1.0)
        # Step 2: Softmax Normalization Heatmap (Red)
        soft_text = Text("Softmax Normalization", font_size=32, color=RED).to_edge(UP)
        # Heatmap representations (Height/Opacity based on score)
        # 8.0 -> High, 2.0 -> Low, 5.0 -> Med
        heights = [2.0, 0.5, 1.2]
        pcts = ["70%", "5%", "25%"]
        heatmap = VGroup()
        for i, (h, pct) in enumerate(zip(heights, pcts)):
            # Bar representing probability
            bar = Rectangle(width=0.8, height=h, color=RED, fill_opacity=0.9)
            bar.move_to(raw_scores[i].get_bottom(), aligned_edge=DOWN)
            # Percentage label
            lbl = Text(pct, font_size=20, color=WHITE).next_to(bar, UP, buff=0.1)
            heatmap.add(VGroup(bar, lbl))
        self.play(
            Transform(op_text, soft_text),
            FadeOut(arrows),
            Transform(raw_scores, heatmap),
            run_time=2.0
        )
        self.wait(1)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
