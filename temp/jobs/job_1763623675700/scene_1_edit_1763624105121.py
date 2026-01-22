
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Visualize the limitation of se", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Create background circle
        bg_circle = Circle(radius=4.5, color=BLUE, fill_opacity=0.05, stroke_opacity=0.3)
        # Create Title
        title = Text("Phani", font_size=48, color=WHITE).to_edge(UP)
        # Create labels
        # Position RNN label below the title
        rnn_label = Text("RNN: Sequential (Bottleneck)", font_size=30, color=RED).next_to(title, DOWN, buff=0.3)
        trans_label = Text("Transformer: Parallel (All Access)", font_size=30, color=GREEN).shift(DOWN * 0.5)
        # --- RNN SETUP (Top) ---
        # Three input tokens
        r1 = Circle(radius=0.3, color=BLUE, fill_opacity=0.5).shift(LEFT * 3 + UP * 1.5)
        r2 = Circle(radius=0.3, color=BLUE, fill_opacity=0.5).shift(LEFT * 1 + UP * 1.5)
        r3 = Circle(radius=0.3, color=BLUE, fill_opacity=0.5).shift(RIGHT * 1 + UP * 1.5)
        # The bottleneck state
        bottleneck = Square(side_length=0.8, color=RED, fill_opacity=0.5).shift(RIGHT * 3 + UP * 1.5)
        # Sequential arrows
        arrow1 = Arrow(r1.get_right(), r2.get_left(), color=WHITE, buff=0.1)
        arrow2 = Arrow(r2.get_right(), r3.get_left(), color=WHITE, buff=0.1)
        arrow3 = Arrow(r3.get_right(), bottleneck.get_left(), color=WHITE, buff=0.1)
        # --- TRANSFORMER SETUP (Bottom) ---
        # Three input tokens
        t1 = Circle(radius=0.3, color=BLUE, fill_opacity=0.5).shift(LEFT * 2.5 + DOWN * 2.5)
        t2 = Circle(radius=0.3, color=BLUE, fill_opacity=0.5).shift(DOWN * 2.5)
        t3 = Circle(radius=0.3, color=BLUE, fill_opacity=0.5).shift(RIGHT * 2.5 + DOWN * 2.5)
        # The attention block (Rectangle representing global context)
        attn_block = Rectangle(width=6, height=0.8, color=GREEN, fill_opacity=0.3).shift(DOWN * 1.2)
        # Connection lines (Attention)
        line1 = Line(t1.get_top(), attn_block.get_bottom() + LEFT * 2, color=YELLOW)
        line2 = Line(t2.get_top(), attn_block.get_bottom(), color=YELLOW)
        line3 = Line(t3.get_top(), attn_block.get_bottom() + RIGHT * 2, color=YELLOW)
        # --- ANIMATION ---
        # 0. Show Background and Title
        self.play(FadeIn(bg_circle), Write(title), run_time=1.0)
        # 1. Show RNN Limitation (Sequential)
        self.play(Write(rnn_label), run_time=0.5)
        self.play(FadeIn(r1), FadeIn(r2), FadeIn(r3), FadeIn(bottleneck), run_time=0.5)
        # Sequential processing: 1 -> 2 -> 3 -> Bottleneck
        self.play(Create(arrow1), run_time=0.6)
        self.play(Create(arrow2), run_time=0.6)
        self.play(Create(arrow3), bottleneck.animate.set_fill(opacity=1.0), run_time=0.6)
        # 2. Show Transformer Advantage (Parallel)
        self.play(Write(trans_label), run_time=0.5)
        self.play(FadeIn(t1), FadeIn(t2), FadeIn(t3), FadeIn(attn_block), run_time=0.5)
        # Parallel processing: All connect at once
        self.play(
            Create(line1),
            Create(line2),
            Create(line3),
            attn_block.animate.set_fill(opacity=0.8),
            run_time=1.5
        )
        self.wait(1)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
