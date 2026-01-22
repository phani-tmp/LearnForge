
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Scene 2: Deconstruct the input", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # 1. Create the Input Sequence (White Column)
        input_rects = VGroup(*[
            Square(side_length=0.6).set_stroke(WHITE, 2).set_fill(WHITE, 0.1) 
            for _ in range(4)
        ]).arrange(DOWN, buff=0)
        input_label = Text("Input", font_size=32, color=WHITE).next_to(input_rects, UP)
        input_group = VGroup(input_rects, input_label).move_to(LEFT * 3.5)
        # 2. Define the Target Components (Q=Red, K=Yellow, V=Blue)
        # Query (Top)
        q_rects = VGroup(*[
            Square(side_length=0.6).set_stroke(RED, 2).set_fill(RED, 0.5) 
            for _ in range(4)
        ]).arrange(DOWN, buff=0)
        q_label = Text("Query", font_size=28, color=RED).next_to(q_rects, UP)
        q_group = VGroup(q_rects, q_label).move_to(RIGHT * 2.5 + UP * 2.5)
        # Key (Middle)
        k_rects = VGroup(*[
            Square(side_length=0.6).set_stroke(YELLOW, 2).set_fill(YELLOW, 0.5) 
            for _ in range(4)
        ]).arrange(DOWN, buff=0)
        k_label = Text("Key", font_size=28, color=YELLOW).next_to(k_rects, UP)
        k_group = VGroup(k_rects, k_label).move_to(RIGHT * 2.5)
        # Value (Bottom)
        v_rects = VGroup(*[
            Square(side_length=0.6).set_stroke(BLUE, 2).set_fill(BLUE, 0.5) 
            for _ in range(4)
        ]).arrange(DOWN, buff=0)
        v_label = Text("Value", font_size=28, color=BLUE).next_to(v_rects, UP)
        v_group = VGroup(v_rects, v_label).move_to(RIGHT * 2.5 + DOWN * 2.5)
        # 3. Define Arrows connecting Input to Components
        arrow_q = Arrow(input_rects.get_right(), q_rects.get_left(), color=RED, buff=0.2)
        arrow_k = Arrow(input_rects.get_right(), k_rects.get_left(), color=YELLOW, buff=0.2)
        arrow_v = Arrow(input_rects.get_right(), v_rects.get_left(), color=BLUE, buff=0.2)
        # --- Animation Sequence (Total ~7.5s) ---
        # Phase 1: Establish Input (1.5s)
        self.play(Create(input_group), run_time=1.5)
        # Phase 2: Deconstruct/Project (2.5s)
        # "Extracting" the vectors from the input
        self.play(
            TransformFromCopy(input_rects, q_rects),
            TransformFromCopy(input_rects, k_rects),
            TransformFromCopy(input_rects, v_rects),
            GrowArrow(arrow_q),
            GrowArrow(arrow_k),
            GrowArrow(arrow_v),
            run_time=2.5
        )
        # Phase 3: Identify Components (1.5s)
        self.play(
            Write(q_label),
            Write(k_label),
            Write(v_label),
            run_time=1.5
        )
        # Phase 4: Hold (2s)
        self.wait(2)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
