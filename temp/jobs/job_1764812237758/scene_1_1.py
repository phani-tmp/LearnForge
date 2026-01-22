
from manim import *
import numpy as np
import random
import math

# Optional imports (will work if installed)
try:
    from manim_physics import *
except ImportError:
    pass
try:
    from manim_ml.neural_network import NeuralNetwork, FeedForwardLayer
except ImportError:
    pass

class MyScene(MovingCameraScene):
    def construct(self):
        # NO HEADER - Handled by UI
        
        # Main Content
        # SLO 1: The Limitations of Recurrent Models (Sequential Computation) - Part 1
        # Duration: ~11.684 seconds
        # 1. Setup Objects
        # Timeline
        timeline_line = Line(start=LEFT * 6, end=RIGHT * 6, color=GREY).to_edge(BOTTOM, buff=1)
        years = VGroup(*[
            Text(str(y), font_size=20, color=GREY_B).move_to(timeline_line.point_from_proportion(i/4))
            for i, y in enumerate(range(2012, 2017))
        ])
        timeline_group = VGroup(timeline_line, years)
        # Podium
        podium_base = Rectangle(width=4, height=1.5, color=GREY_A, fill_color=GREY_E, fill_opacity=1)
        podium_base.move_to(DOWN * 0.5)
        podium_text = Text("State of the Art", font_size=24, color=WHITE).move_to(podium_base.get_center())
        podium = VGroup(podium_base, podium_text)
        # RNN Icon (Circle with loop)
        rnn_circle = Circle(radius=0.6, color=BLUE, fill_opacity=0.3)
        rnn_loop = Arc(radius=0.4, start_angle=PI, angle=1.5*PI, color=BLUE_A).move_to(rnn_circle)
        rnn_arrow = Arrow(rnn_loop.get_end(), rnn_loop.get_end() + UP*0.1 + LEFT*0.1, buff=0, color=BLUE_A, max_stroke_width_to_length_ratio=5)
        rnn_label = Text("RNN", font_size=20).next_to(rnn_circle, UP, buff=0.1)
        rnn_icon = VGroup(rnn_circle, rnn_loop, rnn_arrow, rnn_label).next_to(podium, UP, buff=0).shift(LEFT * 1.2)
        # LSTM Icon (Square with 'gates')
        lstm_sq = Square(side_length=1.2, color=TEAL, fill_opacity=0.3)
        gate_1 = Circle(radius=0.1, color=TEAL_A).move_to(lstm_sq.get_center() + LEFT*0.3 + DOWN*0.3)
        gate_2 = Circle(radius=0.1, color=TEAL_A).move_to(lstm_sq.get_center() + UP*0.3)
        gate_3 = Circle(radius=0.1, color=TEAL_A).move_to(lstm_sq.get_center() + RIGHT*0.3 + DOWN*0.3)
        lstm_lines = VGroup(
            Line(lstm_sq.get_left(), gate_1.get_left(), color=TEAL_B),
            Line(gate_1.get_right(), gate_3.get_left(), color=TEAL_B),
            Line(gate_3.get_right(), lstm_sq.get_right(), color=TEAL_B)
        )
        lstm_label = Text("LSTM / GRU", font_size=20).next_to(lstm_sq, UP, buff=0.1)
        lstm_icon = VGroup(lstm_sq, gate_1, gate_2, gate_3, lstm_lines, lstm_label).next_to(podium, UP, buff=0).shift(RIGHT * 1.2)
        # Crown (Simple Geometry)
        crown_points = [
            [-0.5, 0, 0], [-0.25, 0.5, 0], [0, 0.2, 0], [0.25, 0.5, 0], [0.5, 0, 0]
        ]
        crown = Polygon(*crown_points, color=YELLOW, fill_opacity=0.8, stroke_width=2)
        crown.scale(1.5).next_to(VGroup(rnn_icon, lstm_icon), UP, buff=0.1)
        # Background Streaming Text (Abstract representation)
        bg_lines = VGroup()
        for i in range(10):
            line = Line(LEFT*7, RIGHT*7, color=GREY_A, stroke_width=1, stroke_opacity=0.2)
            line.shift(UP * (3 - i * 0.5))
            bg_lines.add(line)
        # Translation Task Visuals
        input_sent = Text("The cat sat", font_size=36, color=BLUE).move_to(LEFT * 4 + UP * 2)
        arrow_trans = Arrow(LEFT, RIGHT, color=GREY).next_to(input_sent, RIGHT)
        output_sent = Text("Le chat s'est assis", font_size=36, color=GREEN).next_to(arrow_trans, RIGHT)
        # 2. Animations
        # Scene Start (0s - 4s): Timeline and Podium
        self.play(
            Create(timeline_group),
            FadeIn(bg_lines, shift=RIGHT),
            run_time=2
        )
        self.play(
            GrowFromCenter(podium),
            run_time=1
        )
        self.play(
            FadeIn(rnn_icon, shift=DOWN),
            FadeIn(lstm_icon, shift=DOWN),
            run_time=1
        )
        # Scene Middle (4s - 7s): The Kings
        self.play(
            Create(crown),
            Flash(crown, color=YELLOW, line_length=0.2, num_lines=8),
            rnn_icon.animate.set_color(BLUE_B),
            lstm_icon.animate.set_color(TEAL_B),
            run_time=2
        )
        self.wait(1)
        # Scene End (7s - 11.6s): Translation Task
        # Shift podium down to make room for translation
        main_group = VGroup(podium, rnn_icon, lstm_icon, crown)
        self.play(
            main_group.animate.scale(0.7).to_edge(BOTTOM, buff=0.5),
            FadeOut(timeline_group),
            run_time=1.5
        )
        # Streaming text animation
        self.play(Write(input_sent), run_time=1)
        self.play(
            GrowArrow(arrow_trans),
            ReplacementTransform(input_sent.copy(), output_sent),
            run_time=1.5
        )
        self.wait(0.684) # Pad to reach total time
        
        # Dynamic Duration Hold
        # We wait for the specific audio duration passed by the engine
        self.wait(11.684)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
