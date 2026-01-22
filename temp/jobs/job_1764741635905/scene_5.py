
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("SLO 5: The Core Mechanism: Def", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # 1. Setup the Input Representation (The "Token")
        # We represent the input embedding as a vertical rectangle (vector)
        input_vector = Rectangle(height=2, width=0.6, color=WHITE, fill_opacity=0.2)
        input_label = Text("Input", font_size=24).next_to(input_vector, UP)
        input_group = VGroup(input_vector, input_label).move_to(LEFT * 3)
        # 2. Define the Target Representations (Query, Key, Value)
        # Q = Red (Search), K = Yellow (Index), V = Blue (Content)
        # Using rectangles to represent the projected vectors
        q_vec = Rectangle(height=1.5, width=0.5, color=RED, fill_opacity=0.4)
        k_vec = Rectangle(height=1.5, width=0.5, color=YELLOW, fill_opacity=0.4)
        v_vec = Rectangle(height=1.5, width=0.5, color=BLUE, fill_opacity=0.4)
        # Labels for Q, K, V (Using Text, not Text)
        q_text = Text("Query", font_size=20, color=RED).next_to(q_vec, UP)
        k_text = Text("Key", font_size=20, color=YELLOW).next_to(k_vec, UP)
        v_text = Text("Value", font_size=20, color=BLUE).next_to(v_vec, UP)
        # Grouping vectors with their labels
        q_group = VGroup(q_vec, q_text).move_to(RIGHT * 2 + UP * 2)
        k_group = VGroup(k_vec, k_text).move_to(RIGHT * 2)
        v_group = VGroup(v_vec, v_text).move_to(RIGHT * 2 + DOWN * 2)
        # 3. Connection Lines (representing Weight Matrices)
        arrow_q = Arrow(start=input_vector.get_right(), end=q_vec.get_left(), buff=0.1, color=GREY)
        arrow_k = Arrow(start=input_vector.get_right(), end=k_vec.get_left(), buff=0.1, color=GREY)
        arrow_v = Arrow(start=input_vector.get_right(), end=v_vec.get_left(), buff=0.1, color=GREY)
        # Labels for the projections (Wq, Wk, Wv)
        w_q_lbl = Text("Wq", font_size=16).next_to(arrow_q, UP, buff=0)
        w_k_lbl = Text("Wk", font_size=16).next_to(arrow_k, UP, buff=0)
        w_v_lbl = Text("Wv", font_size=16).next_to(arrow_v, UP, buff=0)
        # 4. Animation Sequence
        # A. Introduce Input
        self.play(FadeIn(input_group), run_time=1)
        # B. Project to Q, K, V simultaneously
        self.play(
            GrowArrow(arrow_q),
            GrowArrow(arrow_k),
            GrowArrow(arrow_v),
            FadeIn(w_q_lbl),
            FadeIn(w_k_lbl),
            FadeIn(w_v_lbl),
            run_time=1.5
        )
        # C. Reveal the resulting vectors
        self.play(
            TransformFromCopy(input_vector, q_vec),
            TransformFromCopy(input_vector, k_vec),
            TransformFromCopy(input_vector, v_vec),
            Write(q_text),
            Write(k_text),
            Write(v_text),
            run_time=2
        )
        # D. Brief pause to emphasize the triplet structure
        self.wait(2)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
