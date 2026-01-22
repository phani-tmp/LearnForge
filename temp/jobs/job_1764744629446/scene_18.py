
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("SLO 18: Computational Complexi", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # SLO 18: Computational Complexity and Parallelization Benefits
        # Visualizing Sequential (RNN) vs Parallel (Transformer) processing
        # 1. Setup Groups
        # Left side: RNN (Sequential)
        rnn_title = Text("Recurrent (RNN)", font_size=36, color=BLUE).move_to(LEFT * 3.5 + UP * 2.5)
        rnn_squares = VGroup(*[
            Square(side_length=0.8, fill_opacity=0.2, color=BLUE_E) 
            for _ in range(5)
        ]).arrange(RIGHT, buff=0.2).move_to(LEFT * 3.5)
        # Right side: Transformer (Parallel)
        trans_title = Text("Transformer", font_size=36, color=YELLOW).move_to(RIGHT * 3.5 + UP * 2.5)
        trans_squares = VGroup(*[
            Square(side_length=0.8, fill_opacity=0.2, color=YELLOW_E) 
            for _ in range(5)
        ]).arrange(RIGHT, buff=0.2).move_to(RIGHT * 3.5)
        # Initial Display
        self.play(
            Write(rnn_title),
            FadeIn(rnn_squares),
            Write(trans_title),
            FadeIn(trans_squares),
            run_time=1.5
        )
        # 2. Animate RNN (Sequential Processing)
        # Visual metaphor: A relay race, one activates the next
        rnn_label = Text("Sequential", font_size=24, color=WHITE).next_to(rnn_squares, DOWN)
        self.play(Write(rnn_label), run_time=0.5)
        arrows = VGroup()
        for i in range(5):
            # Highlight current node
            self.play(
                rnn_squares[i].animate.set_fill(BLUE, opacity=0.8).set_stroke(BLUE_A, width=4),
                run_time=0.4
            )
            # If not the last one, draw dependency arrow to next
            if i < 4:
                arrow = Arrow(
                    start=rnn_squares[i].get_right(),
                    end=rnn_squares[i+1].get_left(),
                    buff=0.05,
                    color=BLUE_B,
                    max_tip_length_to_length_ratio=0.4,
                    stroke_width=3
                )
                arrows.add(arrow)
                self.play(Create(arrow), run_time=0.3)
        # 3. Animate Transformer (Parallel Processing)
        # Visual metaphor: Flash mob, everything happens at once
        trans_label = Text("Parallel", font_size=24, color=WHITE).next_to(trans_squares, DOWN)
        self.play(Write(trans_label), run_time=0.5)
        # Create attention lines (all-to-all connections) to show context is available immediately
        attention_lines = VGroup()
        for i in range(5):
            for j in range(i + 1, 5):
                line = ArcBetweenPoints(
                    trans_squares[i].get_top(),
                    trans_squares[j].get_top(),
                    angle=-PI/3,
                    color=YELLOW_A,
                    stroke_opacity=0.3,
                    stroke_width=2
                )
                attention_lines.add(line)
        # EXPLOSION of activity: All squares light up and lines appear simultaneously
        self.play(
            trans_squares.animate.set_fill(YELLOW, opacity=0.8).set_stroke(YELLOW_A, width=4),
            Create(attention_lines),
            run_time=1.0 # Fast!
        )
        # 4. Complexity Comparison Text
        # Replace "Sequential" with "Time: O(n)" and "Parallel" with "Time: O(1)"
        time_n = Text("Time: O(n)", font_size=32, color=RED).next_to(rnn_squares, DOWN, buff=0.5)
        time_1 = Text("Time: O(1)", font_size=32, color=GREEN).next_to(trans_squares, DOWN, buff=0.5)
        self.play(
            ReplacementTransform(rnn_label, time_n),
            ReplacementTransform(trans_label, time_1),
            run_time=1.0
        )
        # 5. Final Emphasis
        # Draw a box around the winner (Transformer)
        winner_box = SurroundingRectangle(VGroup(trans_title, trans_squares, time_1), color=GREEN, buff=0.2)
        check_mark = Text("✓", color=GREEN, font_size=48).next_to(winner_box, RIGHT)
        self.play(
            Create(winner_box),
            Write(check_mark),
            run_time=1.5
        )
        self.wait(2)
        
        # Dynamic Duration Hold
        # We wait for the specific audio duration passed by the engine
        self.wait(13.6)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
