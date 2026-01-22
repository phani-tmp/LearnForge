
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("SLO 5: Defining the Inputs: Qu", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Create the Input representation (e.g., a word embedding)
        input_rect = Rectangle(width=1.0, height=0.5, color=WHITE, fill_opacity=0.5)
        input_label = Text("Input (X)", font_size=24).next_to(input_rect, DOWN)
        input_group = VGroup(input_rect, input_label).to_edge(DOWN, buff=1.0)
        # Create Weight Matrices (represented as geometric transformation boxes)
        w_q_box = Square(side_length=1.0, color=YELLOW, fill_opacity=0.2)
        w_k_box = Square(side_length=1.0, color=TEAL, fill_opacity=0.2)
        w_v_box = Square(side_length=1.0, color=BLUE, fill_opacity=0.2)
        weights_group = VGroup(w_q_box, w_k_box, w_v_box).arrange(RIGHT, buff=1.5).move_to(ORIGIN)
        w_q_label = Text("Wq", font_size=20).move_to(w_q_box)
        w_k_label = Text("Wk", font_size=20).move_to(w_k_box)
        w_v_label = Text("Wv", font_size=20).move_to(w_v_box)
        # Create Output Vectors (Q, K, V)
        q_vec = Arrow(start=DOWN, end=UP, color=YELLOW, buff=0).scale(0.8)
        k_vec = Arrow(start=DOWN, end=UP, color=TEAL, buff=0).scale(0.8)
        v_vec = Arrow(start=DOWN, end=UP, color=BLUE, buff=0).scale(0.8)
        q_vec.next_to(w_q_box, UP, buff=0.5)
        k_vec.next_to(w_k_box, UP, buff=0.5)
        v_vec.next_to(w_v_box, UP, buff=0.5)
        q_label = Text("Query", font_size=24, color=YELLOW).next_to(q_vec, UP)
        k_label = Text("Key", font_size=24, color=TEAL).next_to(k_vec, UP)
        v_label = Text("Value", font_size=24, color=BLUE).next_to(v_vec, UP)
        # Connecting lines from Input to Weights
        lines = VGroup(
            Line(input_rect.get_top(), w_q_box.get_bottom(), color=GREY_B),
            Line(input_rect.get_top(), w_k_box.get_bottom(), color=GREY_B),
            Line(input_rect.get_top(), w_v_box.get_bottom(), color=GREY_B)
        )
        # Animation Sequence
        # 1. Show Input
        self.play(FadeIn(input_group, shift=UP), run_time=1.0)
        # 2. Show Projection Weights
        self.play(
            Create(lines),
            FadeIn(weights_group, shift=UP),
            Write(w_q_label), Write(w_k_label), Write(w_v_label),
            run_time=1.5
        )
        # 3. Transform Input through Weights to create Q, K, V
        # Create copies of input that move to weights, then transform to arrows
        input_copies = VGroup(input_rect.copy(), input_rect.copy(), input_rect.copy())
        self.play(
            input_copies[0].animate.move_to(w_q_box),
            input_copies[1].animate.move_to(w_k_box),
            input_copies[2].animate.move_to(w_v_box),
            run_time=1.0
        )
        self.play(
            Transform(input_copies[0], q_vec),
            Transform(input_copies[1], k_vec),
            Transform(input_copies[2], v_vec),
            run_time=1.0
        )
        # 4. Label the outputs
        self.play(
            Write(q_label),
            Write(k_label),
            Write(v_label),
            run_time=1.0
        )
        self.wait(2)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
