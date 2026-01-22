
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

class MyScene(ThreeDScene):
    def construct(self):
        # NO HEADER - Handled by UI
        
        # --- PREMIUM STYLE CONFIG ---
        self.camera.background_color = "#0f172a" # Dark Slate (SaaS Look)
        Text.set_default(font="Arial", color=WHITE) # Sans-Serif Default
        
        # Style Constants (Available to AI)
        PRIMARY = "#3b82f6"   # Vibrant Blue
        SECONDARY = "#10b981" # Emerald Green
        ACCENT = "#8b5cf6"    # Violet
        TEXT_COLOR = "#f8fafc" # Off-white

        
        # Main Content
        # Setup the data columns for vertical alignment
        col1_vals = ["1500", "2000", "850"]
        col2_vals = ["300", "450", "150"]
        col3_vals = ["3", "4", "2"]
        # Create Text objects for columns (using standard Text, no LaTeX)
        c1 = VGroup(*[Text(t, font_size=32) for t in col1_vals]).arrange(DOWN, buff=0.5)
        c2 = VGroup(*[Text(t, font_size=32) for t in col2_vals]).arrange(DOWN, buff=0.5)
        c3 = VGroup(*[Text(t, font_size=32) for t in col3_vals]).arrange(DOWN, buff=0.5)
        # Group columns to form the grid of numbers
        values = VGroup(c1, c2, c3).arrange(RIGHT, buff=1.0)
        # Create Headers
        h1 = Text("Area", font_size=32, color=YELLOW).next_to(c1, UP, buff=0.5)
        h2 = Text("Price", font_size=32, color=YELLOW).next_to(c2, UP, buff=0.5)
        h3 = Text("Beds", font_size=32, color=YELLOW).next_to(c3, UP, buff=0.5)
        headers = VGroup(h1, h2, h3)
        # Decorative table line
        table_line = Line(
            start=headers.get_corner(DL) + LEFT * 0.2, 
            end=headers.get_corner(DR) + RIGHT * 0.2, 
            color=GREY
        )
        # Group the table elements
        table_group = VGroup(headers, table_line, values).move_to(ORIGIN)
        # 1. Show the Dataset Table
        self.play(FadeIn(table_group, shift=UP), run_time=1.5)
        self.wait(0.5)
        # 2. Transform to Matrix
        # Calculate dimensions for brackets
        h = values.height + 0.4
        w = values.width + 0.4
        # Manually construct brackets using Lines (No LaTeX)
        # Left Bracket
        lb_v = Line(DOWN * h / 2, UP * h / 2, color=BLUE)
        lb_t = Line(lb_v.get_top(), lb_v.get_top() + RIGHT * 0.2, color=BLUE)
        lb_b = Line(lb_v.get_bottom(), lb_v.get_bottom() + RIGHT * 0.2, color=BLUE)
        l_bracket = VGroup(lb_v, lb_t, lb_b).next_to(values, LEFT, buff=0.2)
        # Right Bracket
        rb_v = Line(DOWN * h / 2, UP * h / 2, color=BLUE)
        rb_t = Line(rb_v.get_top(), rb_v.get_top() + LEFT * 0.2, color=BLUE)
        rb_b = Line(rb_v.get_bottom(), rb_v.get_bottom() + LEFT * 0.2, color=BLUE)
        r_bracket = VGroup(rb_v, rb_t, rb_b).next_to(values, RIGHT, buff=0.2)
        brackets = VGroup(l_bracket, r_bracket)
        # Animation: Fade out headers/line, Fade in brackets to form Matrix
        self.play(
            FadeOut(headers, shift=UP),
            FadeOut(table_line),
            FadeIn(brackets),
            run_time=2.0
        )
        # Group the matrix elements for movement
        matrix_group = VGroup(values, brackets)
        # 3. Move Matrix and Show Applications
        self.play(matrix_group.animate.to_edge(LEFT, buff=1.5), run_time=1.5)
        # Create Application Text
        stats_text = Text("Statistics", font_size=36, color=GREEN)
        ml_text = Text("Machine Learning", font_size=36, color=TEAL)
        # Position text to the right
        stats_text.next_to(matrix_group, RIGHT, buff=3.0).shift(UP * 1.5)
        ml_text.next_to(matrix_group, RIGHT, buff=3.0).shift(DOWN * 1.5)
        # Create connecting arrows
        arrow_stats = Arrow(matrix_group.get_right(), stats_text.get_left(), color=GREY, buff=0.2)
        arrow_ml = Arrow(matrix_group.get_right(), ml_text.get_left(), color=GREY, buff=0.2)
        # Show Statistics connection
        self.play(
            Create(arrow_stats),
            Write(stats_text),
            run_time=1.5
        )
        # Show Machine Learning connection
        self.play(
            Create(arrow_ml),
            Write(ml_text),
            run_time=1.5
        )
        # Final hold
        self.wait(2.4)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 10.916
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
