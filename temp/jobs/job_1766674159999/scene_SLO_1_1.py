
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
        # 1. Text Setup
        title_start = Text("Data Science from Scratch", font_size=48, color=BLUE)
        title_chapter = Text("Chapter 4: Linear Algebra", font_size=48, color=YELLOW)
        # 2. Toolbox Construction (Geometric Primitives)
        # Body of the toolbox
        box_body = Rectangle(height=2.0, width=3.5, color=GREY, fill_opacity=1, stroke_color=WHITE)
        # Lid of the toolbox
        box_lid = Rectangle(height=0.6, width=3.7, color=GREY_B, fill_opacity=1, stroke_color=WHITE)
        box_lid.next_to(box_body, UP, buff=0)
        # Handle
        handle = Arc(radius=0.5, start_angle=0, angle=PI, color=WHITE, stroke_width=4)
        handle.next_to(box_lid, UP, buff=-0.1)
        # Grouping the closed toolbox
        toolbox = VGroup(box_body, box_lid, handle)
        toolbox.move_to(DOWN * 0.5)
        # 3. Mathematical Symbols (The "Tools")
        # Sigma
        sym_sigma = Text("∑", font_size=48, color=WHITE)
        # Vector v (Text + Arrow)
        sym_v = Text("v", font_size=48, color=GREEN)
        v_arrow = Arrow(start=ORIGIN, end=RIGHT * 0.5, color=GREEN, buff=0, stroke_width=4)
        v_arrow.next_to(sym_v, UP, buff=0.1)
        sym_vector = VGroup(sym_v, v_arrow)
        # Matrix brackets
        sym_matrix = Text("[ A ]", font_size=48, color=BLUE)
        # Group symbols and place inside box initially
        tools = VGroup(sym_sigma, sym_vector, sym_matrix)
        tools.arrange(RIGHT, buff=0.5)
        tools.move_to(box_body.get_center())
        tools.set_opacity(0) # Hidden initially
        # 4. Animation Sequence
        # Narration: "To truly understand data science..."
        self.play(Write(title_start), run_time=2.0)
        self.wait(1.0)
        # Narration: "...we must build our tools from scratch."
        # Transition to Chapter Title
        self.play(
            ReplacementTransform(title_start, title_chapter),
            run_time=1.5
        )
        self.play(title_chapter.animate.to_edge(UP), run_time=1.0)
        # Narration: "Chapter 4 introduces the foundation of our mathematical toolkit..."
        # Bring in the toolbox
        self.play(FadeIn(toolbox, shift=UP), run_time=1.5)
        # Narration: "...Linear Algebra."
        # Open the toolbox
        lid_group = VGroup(box_lid, handle)
        self.play(
            lid_group.animate.shift(UP * 2).rotate(PI/8, about_point=lid_group.get_left()),
            tools.animate.set_opacity(1).shift(UP * 0.5),
            run_time=2.0
        )
        # Float the tools out
        self.play(
            tools.animate.arrange(RIGHT, buff=1.0).move_to(UP * 0.5),
            box_body.animate.set_opacity(0.5),
            run_time=2.0
        )
        self.wait(1.0)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 10.964
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
