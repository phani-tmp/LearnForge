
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
        # Create the icons
        # 1. Latency (Clock)
        clock_circle = Circle(radius=0.5, color=BLUE, stroke_width=4)
        hour_hand = Line(ORIGIN, UP * 0.3, color=WHITE, stroke_width=3)
        minute_hand = Line(ORIGIN, RIGHT * 0.3, color=WHITE, stroke_width=3)
        clock_icon = VGroup(clock_circle, hour_hand, minute_hand)
        clock_text = Text("Latency", font_size=20, color=BLUE).next_to(clock_icon, DOWN, buff=0.1)
        latency_group = VGroup(clock_icon, clock_text)
        # 2. Memory (RAM Chip)
        chip_body = Rectangle(width=0.8, height=1.0, color=GREEN, fill_opacity=0.2, stroke_width=3)
        legs_l = VGroup(*[Line(ORIGIN, LEFT*0.2).move_to(chip_body.get_left() + UP*y + LEFT*0.1) for y in [-0.3, 0, 0.3]])
        legs_r = VGroup(*[Line(ORIGIN, RIGHT*0.2).move_to(chip_body.get_right() + UP*y + RIGHT*0.1) for y in [-0.3, 0, 0.3]])
        ram_icon = VGroup(chip_body, legs_l, legs_r)
        ram_text = Text("Memory", font_size=20, color=GREEN).next_to(ram_icon, DOWN, buff=0.1)
        memory_group = VGroup(ram_icon, ram_text)
        # 3. FLOPs (Calculation Symbol)
        calc_box = Square(side_length=1.0, color=RED, stroke_width=3)
        calc_sym = Text("±÷", font_size=32, color=RED)
        flops_icon = VGroup(calc_box, calc_sym)
        flops_text = Text("FLOPs", font_size=20, color=RED).next_to(flops_icon, DOWN, buff=0.1)
        flops_group = VGroup(flops_icon, flops_text)
        # Arrange icons initially at the top
        icons_row = VGroup(latency_group, memory_group, flops_group).arrange(RIGHT, buff=1.5).to_edge(UP, buff=1)
        # Create the Balance Scale
        fulcrum = Triangle(color=WHITE, fill_opacity=1).scale(0.3).move_to(DOWN * 2)
        beam = Line(LEFT * 4, RIGHT * 4, color=GREY, stroke_width=6).next_to(fulcrum, UP, buff=0)
        left_string = Line(beam.get_left(), beam.get_left() + DOWN * 1.5, color=GREY_C)
        right_string = Line(beam.get_right(), beam.get_right() + DOWN * 1.5, color=GREY_C)
        left_pan = Arc(radius=1, start_angle=PI, angle=PI, color=GREY_C).move_to(left_string.get_end() + DOWN*0.2)
        right_pan = Arc(radius=1, start_angle=PI, angle=PI, color=GREY_C).move_to(right_string.get_end() + DOWN*0.2)
        scale_group = VGroup(fulcrum, beam, left_string, right_string, left_pan, right_pan)
        # Create the Brain (Intelligence)
        brain_dots = VGroup(*[Dot(color=YELLOW, radius=0.08) for _ in range(7)])
        brain_dots.arrange_in_grid(rows=2, cols=4, buff=0.3)
        brain_edges = VGroup()
        for i in range(len(brain_dots)-1):
            brain_edges.add(Line(brain_dots[i].get_center(), brain_dots[i+1].get_center(), stroke_width=1, color=YELLOW_A))
            if i < len(brain_dots)-4:
                 brain_edges.add(Line(brain_dots[i].get_center(), brain_dots[i+4].get_center(), stroke_width=1, color=YELLOW_A))
        brain_icon = VGroup(brain_edges, brain_dots).move_to(right_pan.get_center() + UP*0.5)
        brain_glow = brain_icon.copy().set_color(YELLOW).set_opacity(0.3).scale(1.2)
        brain_full = VGroup(brain_glow, brain_icon)
        brain_label = Text("Intelligence", font_size=20, color=YELLOW).next_to(brain_full, UP, buff=0.2)
        brain_group = VGroup(brain_full, brain_label)
        # ANIMATION SEQUENCE (Total ~12.5s)
        # 1. Introduce the factors (Speed, Memory, FLOPs)
        # Narration: "Efficiency in this context isn't just about speed."
        self.play(FadeIn(icons_row, shift=DOWN), run_time=2.0)
        # 2. Highlight specific terms
        # Narration: "It is about optimizing floating-point operations, minimizing memory usage..."
        self.play(
            flops_group.animate.scale(1.1),
            memory_group.animate.scale(1.1),
            run_time=1.5
        )
        self.play(
            flops_group.animate.scale(1/1.1),
            memory_group.animate.scale(1/1.1),
            latency_group.animate.pulse(1.2), # "...and reducing latency"
            run_time=1.5
        )
        # 3. Bring in the scale and move items
        # Narration: "...all while trying to keep the model smart."
        self.play(Create(scale_group), run_time=1.5)
        # Move resources to left pan
        target_left = left_pan.get_center() + UP*0.8
        self.play(
            latency_group.animate.scale(0.6).move_to(target_left + LEFT*0.6 + UP*0.3),
            memory_group.animate.scale(0.6).move_to(target_left),
            flops_group.animate.scale(0.6).move_to(target_left + RIGHT*0.6 + UP*0.3),
            run_time=2.0
        )
        # Appear Brain on right pan
        brain_group.move_to(right_pan.get_center() + UP*0.8)
        self.play(FadeIn(brain_group), run_time=1.5)
        # 4. Balancing Act
        # Rotate beam to show balance/trade-off
        # We rotate the beam and strings, and move pans vertically
        rotation_angle = -5 * DEGREES # Slight tilt towards resources (they are heavy/costly)
        self.play(
            Rotate(beam, angle=rotation_angle, about_point=fulcrum.get_top()),
            Rotate(left_string, angle=rotation_angle, about_point=fulcrum.get_top()),
            Rotate(right_string, angle=rotation_angle, about_point=fulcrum.get_top()),
            # Manually adjust pans and contents to follow the strings vertically roughly
            left_pan.animate.shift(DOWN * 0.3),
            VGroup(latency_group, memory_group, flops_group).animate.shift(DOWN * 0.3),
            right_pan.animate.shift(UP * 0.3),
            brain_group.animate.shift(UP * 0.3),
            run_time=2.0,
            rate_func=there_and_back_with_pause
        )
        self.wait(0.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 12.572
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
