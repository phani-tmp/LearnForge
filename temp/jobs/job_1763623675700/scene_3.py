
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Illustrate how weighted sums o", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # 1. Setup Value Vectors (Top Row)
        val_box_1 = Square(side_length=1.2, color=BLUE)
        val_box_2 = Square(side_length=1.2, color=BLUE)
        val_box_3 = Square(side_length=1.2, color=BLUE)
        val_group = VGroup(val_box_1, val_box_2, val_box_3).arrange(RIGHT, buff=2.0).shift(UP * 2)
        # Labels for Values
        lbl_1 = Text("Val 1", font_size=24, color=WHITE).move_to(val_box_1)
        lbl_2 = Text("Val 2", font_size=24, color=WHITE).move_to(val_box_2)
        lbl_3 = Text("Val 3", font_size=24, color=WHITE).move_to(val_box_3)
        lbl_group = VGroup(lbl_1, lbl_2, lbl_3)
        # 2. Setup Context Vector (Bottom)
        context_box = Rectangle(width=4, height=1.2, color=GREEN).shift(DOWN * 2)
        context_text = Text("New Context", font_size=36, color=GREEN).move_to(context_box)
        # 3. Setup Weighted Connections (Arrows)
        # Thickness represents weight
        arrow_1 = Arrow(start=val_box_1.get_bottom(), end=context_box.get_top(), color=YELLOW, stroke_width=2, buff=0.1)
        arrow_2 = Arrow(start=val_box_2.get_bottom(), end=context_box.get_top(), color=YELLOW, stroke_width=10, buff=0.1) # High weight
        arrow_3 = Arrow(start=val_box_3.get_bottom(), end=context_box.get_top(), color=YELLOW, stroke_width=5, buff=0.1)
        # Weight Labels
        w_lbl_1 = Text("Low", font_size=16, color=YELLOW).next_to(arrow_1, LEFT, buff=0)
        w_lbl_2 = Text("High", font_size=16, color=YELLOW).next_to(arrow_2, RIGHT, buff=0)
        # 4. Animation: Aggregation "Chunks"
        # Representing the portion of the value being taken
        chunk_1 = Rectangle(width=0.5, height=0.5, color=BLUE, fill_opacity=0.5).move_to(val_box_1)
        chunk_2 = Rectangle(width=1.5, height=0.5, color=BLUE, fill_opacity=0.8).move_to(val_box_2) # Bigger chunk
        chunk_3 = Rectangle(width=0.8, height=0.5, color=BLUE, fill_opacity=0.6).move_to(val_box_3)
        chunks = VGroup(chunk_1, chunk_2, chunk_3)
        # 5. Execution Sequence
        self.play(Create(val_group), Write(lbl_group), run_time=1.0)
        self.play(FadeIn(arrow_1), FadeIn(arrow_2), FadeIn(arrow_3), Write(w_lbl_1), Write(w_lbl_2), run_time=1.0)
        # Show chunks appearing then flowing down
        self.play(FadeIn(chunks), run_time=0.5)
        self.play(
            chunk_1.animate.move_to(context_box.get_left() + RIGHT*0.5),
            chunk_2.animate.move_to(context_box),
            chunk_3.animate.move_to(context_box.get_right() + LEFT*0.5),
            run_time=2.0
        )
        # Merge into final context
        self.play(
            Transform(chunks, context_box),
            FadeIn(context_text),
            FadeOut(arrow_1), FadeOut(arrow_2), FadeOut(arrow_3),
            FadeOut(w_lbl_1), FadeOut(w_lbl_2),
            run_time=1.5
        )
        self.wait(1)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
