
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Visualize the computation of a", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # 1. Setup the visuals: Query (Blue) and Keys (Green)
        query_box = Square(side_length=1.2, color=BLUE, fill_opacity=0.6).shift(LEFT * 5)
        query_label = Text("Query", font_size=24, color=BLUE).next_to(query_box, UP)
        # Create 3 Key vectors arranged vertically
        keys = VGroup(*[
            Square(side_length=1.0, color=GREEN, fill_opacity=0.6) 
            for _ in range(3)
        ]).arrange(DOWN, buff=1.5).shift(LEFT * 1)
        keys_label = Text("Keys", font_size=24, color=GREEN).next_to(keys, UP)
        self.play(
            Create(query_box), Write(query_label),
            Create(keys), Write(keys_label),
            run_time=1.5
        )
        # 2. Dot Product Phase: Visualize comparison
        # Draw arrows from Query to Keys to represent dot product calculation
        arrows = VGroup(*[
            Arrow(start=query_box.get_right(), end=key.get_left(), color=WHITE, buff=0.1)
            for key in keys
        ])
        # Raw scores resulting from the dot product (simulated numbers)
        raw_scores = VGroup(
            Text("High", font_size=24, color=WHITE),
            Text("Low", font_size=24, color=WHITE),
            Text("Med", font_size=24, color=WHITE)
        )
        for score, key in zip(raw_scores, keys):
            score.next_to(key, RIGHT, buff=0.5)
        self.play(GrowFromPoint(arrows, query_box.get_center()), run_time=1)
        self.play(Write(raw_scores), run_time=1)
        # 3. Softmax Phase: Convert scores to weights (Yellow Bars)
        # The width of the bar represents the attention weight
        weights = VGroup(
            Rectangle(width=2.5, height=0.4, color=YELLOW, fill_opacity=0.8), # High weight
            Rectangle(width=0.5, height=0.4, color=YELLOW, fill_opacity=0.8), # Low weight
            Rectangle(width=1.5, height=0.4, color=YELLOW, fill_opacity=0.8)  # Medium weight
        )
        for weight, score in zip(weights, raw_scores):
            weight.move_to(score.get_center())
            weight.align_to(score, LEFT)
        softmax_label = Text("Softmax Weights", font_size=20, color=YELLOW).next_to(weights, UP)
        # Transform text scores into visual weight bars
        self.play(
            Transform(raw_scores, weights),
            FadeIn(softmax_label),
            run_time=1.5
        )
        # 4. Aggregation: Generate Context (Red)
        # Show weights flowing into the final context vector
        context_box = Square(side_length=1.2, color=RED, fill_opacity=0.8).shift(RIGHT * 5)
        context_label = Text("Context", font_size=24, color=RED).next_to(context_box, UP)
        flow_lines = VGroup(*[
            Line(start=w.get_right(), end=context_box.get_left(), color=YELLOW)
            for w in weights
        ])
        self.play(
            Create(flow_lines),
            Create(context_box),
            Write(context_label),
            run_time=1.5
        )
        self.wait(1)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
