
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Deconstruct the mechanics of S", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Setup: Input Vector
        input_rect = Rectangle(height=0.8, width=2, color=WHITE)
        input_text = Text("Input Token", font_size=24, color=WHITE).move_to(input_rect)
        input_group = VGroup(input_rect, input_text).to_edge(UP)
        # Setup: Q, K, V Matrices (The Trio)
        q_box = Square(side_length=1.2, color=BLUE)
        q_lbl = Text("Query", font_size=20, color=BLUE).move_to(q_box)
        q_group = VGroup(q_box, q_lbl).move_to(LEFT * 3 + UP * 0.5)
        k_box = Square(side_length=1.2, color=GREEN)
        k_lbl = Text("Key", font_size=20, color=GREEN).move_to(k_box)
        k_group = VGroup(k_box, k_lbl).move_to(UP * 0.5)
        v_box = Square(side_length=1.2, color=YELLOW)
        v_lbl = Text("Value", font_size=20, color=YELLOW).move_to(v_box)
        v_group = VGroup(v_box, v_lbl).move_to(RIGHT * 3 + UP * 0.5)
        # Setup: Attention Mechanism (Interaction)
        attn_circle = Circle(radius=0.6, color=WHITE).move_to(DOWN * 1.5)
        attn_text = Text("Weights", font_size=18, color=WHITE).move_to(attn_circle)
        # Setup: Output
        out_rect = Rectangle(height=0.8, width=2, color=RED).move_to(DOWN * 3)
        out_text = Text("Context", font_size=24, color=RED).move_to(out_rect)
        out_group = VGroup(out_rect, out_text)
        # Animation Sequence (Total ~7 seconds)
        # 1. Input creates Q, K, V
        self.play(FadeIn(input_group), run_time=0.5)
        self.play(
            Create(Arrow(input_group.get_bottom(), q_group.get_top(), color=BLUE)),
            Create(Arrow(input_group.get_bottom(), k_group.get_top(), color=GREEN)),
            Create(Arrow(input_group.get_bottom(), v_group.get_top(), color=YELLOW)),
            FadeIn(q_group), FadeIn(k_group), FadeIn(v_group),
            run_time=1.5
        )
        # 2. Q searches K (Dot Product)
        q_arrow = Arrow(q_group.get_bottom(), attn_circle.get_top(), color=BLUE)
        k_arrow = Arrow(k_group.get_bottom(), attn_circle.get_top(), color=GREEN)
        self.play(
            Create(q_arrow), 
            Create(k_arrow),
            Create(attn_circle),
            Write(attn_text),
            run_time=1.5
        )
        # 3. Weights apply to V to create Output
        v_arrow = Arrow(v_group.get_bottom(), out_group.get_right(), color=YELLOW)
        w_arrow = Arrow(attn_circle.get_bottom(), out_group.get_top(), color=WHITE)
        self.play(
            Create(v_arrow),
            Create(w_arrow),
            FadeIn(out_group),
            run_time=2
        )
        self.wait(1)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
