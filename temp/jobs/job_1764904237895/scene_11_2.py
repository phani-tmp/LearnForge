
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
try:
    from manim_chemistry import *
except ImportError:
    pass

class MyScene(MovingCameraScene):
    def construct(self):
        # NO HEADER - Handled by UI
        
        # Main Content
        # SLO 11: Performance Results: High Accuracy Rates for Sepsis and Wound Infection - Part 2
        # Duration: ~10.868 seconds
        # 1. Setup Objects
        # Card container
        card_frame = RoundedRectangle(corner_radius=0.3, width=6, height=4, color=BLUE_E, stroke_width=4)
        card_fill = RoundedRectangle(corner_radius=0.3, width=6, height=4, fill_color=BLACK, fill_opacity=0.8, stroke_opacity=0)
        card_group = VGroup(card_fill, card_frame)
        card_title = Text("Sepsis Prediction", font_size=32, color=BLUE).next_to(card_frame.get_top(), DOWN, buff=0.3)
        # Bloodstream Icon (Geometric representation)
        # Outer vessel
        vessel = Circle(radius=1.0, color=RED_E, stroke_width=4)
        # Blood cells (simple filled circles)
        cell_1 = Circle(radius=0.2, fill_color=RED, fill_opacity=0.8, stroke_width=0).move_to(UP * 0.3 + LEFT * 0.2)
        cell_2 = Circle(radius=0.2, fill_color=RED, fill_opacity=0.8, stroke_width=0).move_to(DOWN * 0.4 + RIGHT * 0.3)
        cell_3 = Circle(radius=0.15, fill_color=RED, fill_opacity=0.8, stroke_width=0).move_to(LEFT * 0.5)
        cell_4 = Circle(radius=0.25, fill_color=RED, fill_opacity=0.8, stroke_width=0).move_to(RIGHT * 0.4 + UP * 0.4)
        blood_icon = VGroup(vessel, cell_1, cell_2, cell_3, cell_4).move_to(card_frame.get_center())
        # Scan Line
        scan_line = Line(start=UP*1.2, end=DOWN*1.2, color=TEAL).move_to(blood_icon.get_left())
        scan_line.set_opacity(0)
        # Checkmark and Label
        check_part1 = Line(ORIGIN, DR * 0.2 + DL * 0.1, stroke_width=6, color=GREEN)
        check_part2 = Line(DR * 0.2 + DL * 0.1, UR * 0.6 + RIGHT * 0.2, stroke_width=6, color=GREEN)
        checkmark = VGroup(check_part1, check_part2).move_to(blood_icon.get_center())
        confidence_text = Text("High Confidence", font_size=24, color=GREEN).next_to(blood_icon, DOWN, buff=0.2)
        # Timeline Visuals
        timeline_line = Line(start=LEFT*2.5, end=RIGHT*2.5, color=GREY)
        tick_start = Line(UP*0.1, DOWN*0.1, color=GREY).move_to(timeline_line.get_start())
        tick_end = Line(UP*0.1, DOWN*0.1, color=GREY).move_to(timeline_line.get_end())
        timeline_group = VGroup(timeline_line, tick_start, tick_end).shift(DOWN * 0.5)
        dot_detection = Dot(color=GREEN).move_to(timeline_line.point_from_proportion(0.15))
        label_detection = Text("Detection", font_size=18, color=GREEN).next_to(dot_detection, UP)
        dot_critical = Dot(color=RED).move_to(timeline_line.point_from_proportion(0.85))
        label_critical = Text("Critical Event", font_size=18, color=RED).next_to(dot_critical, UP)
        # Window bracket
        window_brace = Brace(Line(dot_detection.get_center(), dot_critical.get_center()), DOWN, buff=0.1)
        window_text = Text("Time for Intervention", font_size=16, color=YELLOW).next_to(window_brace, DOWN)
        # 2. Animation Sequence
        # Intro: Card zooms in slightly
        self.play(
            FadeIn(card_group),
            Write(card_title),
            run_time=1.0
        )
        # Show Blood Icon
        self.play(FadeIn(blood_icon), run_time=0.8)
        # Scan Effect
        scan_line.set_opacity(1)
        self.play(
            scan_line.animate.move_to(blood_icon.get_right()),
            run_time=1.5,
            rate_func=linear
        )
        self.play(FadeOut(scan_line), run_time=0.2)
        # Show High Confidence Result
        self.play(
            blood_icon.animate.set_opacity(0.3),
            Create(checkmark),
            Write(confidence_text),
            run_time=1.0
        )
        # Transition to Timeline
        # Move title up, fade out icon/check, bring in timeline
        self.play(
            FadeOut(blood_icon),
            FadeOut(checkmark),
            FadeOut(confidence_text),
            card_group.animate.stretch_to_fit_height(5.5).shift(UP*0.2),
            card_title.animate.shift(UP*0.5),
            run_time=1.0
        )
        # Animate Timeline events
        self.play(Create(timeline_group), run_time=0.8)
        # 1. Early Detection
        self.play(
            FadeIn(dot_detection, scale=0.5),
            Write(label_detection),
            run_time=0.8
        )
        # 2. Time passes... show gap
        self.wait(0.5)
        # 3. Critical Event (Visualizing the prediction distance)
        self.play(
            FadeIn(dot_critical, scale=0.5),
            Write(label_critical),
            run_time=0.8
        )
        # 4. Highlight the gap
        self.play(
            GrowFromCenter(window_brace),
            FadeIn(window_text, shift=UP*0.1),
            run_time=1.0
        )
        # Hold for narration
        self.wait(1.4)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 10.868
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
