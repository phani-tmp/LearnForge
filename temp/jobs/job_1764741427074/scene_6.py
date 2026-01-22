
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("SLO 6: The Attention Metaphor:", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # 1. Setup Objects representing Query, Keys, and Values
        # Query (The Searcher)
        q_circle = Circle(radius=0.5, color=YELLOW, fill_opacity=0.5)
        q_label = Text("Q", font_size=36, color=WHITE)
        query = VGroup(q_circle, q_label).shift(LEFT * 4)
        # Keys (The Labels) and Values (The Content)
        kv_group = VGroup()
        key_rects = []
        val_rects = []
        for i in range(3):
            # Key
            k = Square(side_length=0.8, color=BLUE, fill_opacity=0.5)
            k_lbl = Text("K", font_size=24).move_to(k)
            key_grp = VGroup(k, k_lbl)
            # Value
            v = Rectangle(width=1.5, height=0.8, color=TEAL, fill_opacity=0.5)
            v_lbl = Text("V", font_size=24).move_to(v)
            val_grp = VGroup(v, v_lbl)
            # Arrange Key and Value side by side
            pair = VGroup(key_grp, val_grp).arrange(RIGHT, buff=0.1)
            kv_group.add(pair)
            key_rects.append(key_grp)
            val_rects.append(val_grp)
        # Arrange the 3 pairs vertically
        kv_group.arrange(DOWN, buff=0.5).shift(RIGHT * 0.5)
        # Labels
        q_title = Text("Query", font_size=20, color=YELLOW).next_to(query, UP)
        kv_title = Text("Key-Value Pairs", font_size=20, color=BLUE).next_to(kv_group, UP)
        # 2. Introduction Animation
        self.play(
            FadeIn(query, shift=RIGHT),
            Write(q_title),
            FadeIn(kv_group, shift=LEFT),
            Write(kv_title),
            run_time=1.5
        )
        # 3. The "Attention" Mechanism (Comparing Q to K)
        # Draw lines from Query to all Keys
        lines = VGroup()
        for k_rect in key_rects:
            l = Line(query.get_right(), k_rect.get_left(), color=GREY)
            lines.add(l)
        self.play(Create(lines), run_time=1.0)
        # 4. Calculate Weights (Simulate a match with the middle key)
        # The middle line gets thick/yellow, others fade
        target_idx = 1 # Middle one
        lines[target_idx].set_color(YELLOW)
        self.play(
            lines[0].animate.set_stroke(opacity=0.2),
            lines[2].animate.set_stroke(opacity=0.2),
            lines[target_idx].animate.set_stroke(width=8),
            key_rects[target_idx].animate.set_color(YELLOW), # Key lights up
            run_time=1.0
        )
        # 5. Retrieve the Value (Weighted Sum metaphor)
        # The middle Value moves to the output
        output_v = val_rects[target_idx].copy()
        output_label = Text("Context", font_size=20).next_to(output_v, DOWN)
        self.play(
            output_v.animate.move_to(RIGHT * 5),
            FadeIn(output_label, shift=UP),
            run_time=1.5
        )
        self.wait(1)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
