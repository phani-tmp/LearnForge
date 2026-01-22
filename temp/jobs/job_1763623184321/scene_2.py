
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Visualize the calculation of a", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # 1. Setup nodes: Query (Left) and Keys (Right)
        query_circle = Circle(radius=0.7, color=BLUE, fill_opacity=0.5).to_edge(LEFT, buff=1.5)
        query_word = Text("cat", font_size=24, color=WHITE).move_to(query_circle)
        query_label = Text("Query", font_size=16, color=BLUE).next_to(query_circle, UP)
        keys_group = VGroup()
        words = ["The", "cat", "sat"]
        for word in words:
            c = Circle(radius=0.7, color=GREEN, fill_opacity=0.5)
            t = Text(word, font_size=24, color=WHITE).move_to(c)
            keys_group.add(VGroup(c, t))
        keys_group.arrange(DOWN, buff=0.5).to_edge(RIGHT, buff=1.5)
        keys_label = Text("Keys", font_size=16, color=GREEN).next_to(keys_group, UP)
        # 2. Animate Appearance (1.5s)
        self.play(
            FadeIn(query_circle), Write(query_word), Write(query_label),
            FadeIn(keys_group), Write(keys_label),
            run_time=1.5
        )
        # 3. Visualize Dot Products (Raw Scores) (2s)
        connections = VGroup()
        for key_node in keys_group:
            # Draw line from Query to each Key
            line = Line(query_circle.get_right(), key_node[0].get_left(), color=WHITE, stroke_width=2)
            connections.add(line)
        calc_text = Text("Dot Product", font_size=24, color=YELLOW).move_to(connections.get_center()).shift(UP*1.5)
        self.play(
            Create(connections),
            Write(calc_text),
            run_time=2
        )
        # 4. Visualize Softmax (Weights) (2.5s)
        # We simulate weights: Low, Medium, High (Red)
        weighted_lines = VGroup()
        widths = [2, 4, 10] # Thickness represents attention weight
        colors = [WHITE, WHITE, RED]
        for i, line in enumerate(connections):
            # Create new lines with updated thickness and color
            new_line = Line(line.get_start(), line.get_end())
            new_line.set_stroke(width=widths[i], color=colors[i])
            weighted_lines.add(new_line)
        softmax_text = Text("Softmax Weights", font_size=24, color=RED).move_to(calc_text)
        self.play(
            Transform(connections, weighted_lines),
            Transform(calc_text, softmax_text),
            run_time=2.5
        )
        self.wait(1)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
