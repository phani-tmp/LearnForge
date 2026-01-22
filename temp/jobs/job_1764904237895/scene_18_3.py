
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
        # 1. SETUP VISUAL ELEMENTS
        # EHR Interface (The Screen)
        screen_frame = RoundedRectangle(corner_radius=0.2, height=5, width=4, color=GREY_C, fill_opacity=0.1)
        screen_frame.to_edge(RIGHT, buff=1.5)
        header_bar = Rectangle(height=0.6, width=4, color=BLUE_E, fill_opacity=1)
        header_bar.align_to(screen_frame, UP)
        header_text = Text("EHR: Patient History", font_size=20, color=WHITE).move_to(header_bar)
        # Data Fields
        # We will create rows. Some are robust, some will "fail".
        def create_data_row(label, value, color=GREEN):
            row_group = VGroup()
            lbl = Text(label, font_size=18, color=GREY_A).align_to(ORIGIN, LEFT)
            val = Text(value, font_size=18, color=color).next_to(lbl, RIGHT, buff=0.2)
            row_group.add(lbl, val)
            return row_group
        # Initial "Clean" State
        row1 = create_data_row("Heart Rate:", "72 bpm")
        row2 = create_data_row("BP:", "120/80")
        row3 = create_data_row("Symptom Log:", "Detailed") # Will fail
        row4 = create_data_row("Lab Panel:", "Complete")   # Will fail
        data_group = VGroup(row1, row2, row3, row4).arrange(DOWN, buff=0.6, aligned_edge=LEFT)
        data_group.move_to(screen_frame.get_center() + DOWN * 0.3)
        data_group.align_to(screen_frame, LEFT).shift(RIGHT * 0.4)
        ehr_group = VGroup(screen_frame, header_bar, header_text, data_group)
        # AI Representation (Neural Node)
        # Using geometric primitives as per style guide
        ai_node_outer = Circle(radius=0.5, color=BLUE, fill_opacity=0.2)
        ai_node_inner = Circle(radius=0.3, color=WHITE, stroke_width=2)
        ai_label = Text("AI Model", font_size=16).next_to(ai_node_outer, UP)
        ai_group = VGroup(ai_node_outer, ai_node_inner, ai_label).to_edge(LEFT, buff=2)
        # 2. ANIMATION SEQUENCE (Total ~13 seconds)
        # NARRATION: "Retrospective analysis relies entirely on the accuracy of past documentation."
        # Action: Fade in EHR, show clean data.
        self.play(
            FadeIn(ehr_group, shift=LEFT),
            run_time=2
        )
        self.wait(1)
        # NARRATION: "If original clinicians failed to record specific symptoms or vitals..."
        # Action: Transform rows 3 and 4 to "Missing" state with a glitch effect.
        missing_row3 = create_data_row("Symptom Log:", "[MISSING]", color=RED)
        missing_row3.move_to(row3)
        missing_row3.align_to(row3, LEFT)
        missing_row4 = create_data_row("Lab Panel:", "[NULL]", color=RED)
        missing_row4.move_to(row4)
        missing_row4.align_to(row4, LEFT)
        # Glitch/Transform animation
        self.play(
            ReplacementTransform(row3, missing_row3),
            ReplacementTransform(row4, missing_row4),
            run_time=0.5
        )
        # Flicker effect for emphasis
        self.play(
            missing_row3[1].animate.set_opacity(0.2),
            missing_row4[1].animate.set_opacity(0.2),
            run_time=0.2
        )
        self.play(
            missing_row3[1].animate.set_opacity(1),
            missing_row4[1].animate.set_opacity(1),
            run_time=0.2
        )
        self.wait(2)
        # NARRATION: "...the AI cannot learn from those missing data points."
        # Action: AI appears, tries to connect.
        self.play(GrowFromCenter(ai_group), run_time=1)
        # Connections
        # Good connection to Row 1
        line_good = Line(ai_node_outer.get_right(), row1.get_left(), color=BLUE_B)
        # Bad connection to Row 3 (Missing)
        line_bad = Line(ai_node_outer.get_right(), missing_row3.get_left(), color=GREY)
        self.play(Create(line_good), run_time=1)
        # Animate data flowing/learning on good line
        dot_good = Dot(color=YELLOW).move_to(line_good.get_start())
        self.play(MoveAlongPath(dot_good, line_good), run_time=1)
        self.play(Flash(row1, color=GREEN, flash_radius=0.5), FadeOut(dot_good), run_time=0.5)
        # Attempt bad connection
        self.play(Create(line_bad), run_time=1)
        # Fail effect
        cross = Cross(scale_factor=0.2, stroke_width=4, color=RED).move_to(line_bad.get_end())
        self.play(
            line_bad.animate.set_color(RED),
            Create(cross),
            run_time=0.5
        )
        # Text indication
        fail_text = Text("Input Invalid", font_size=14, color=RED).next_to(cross, UP, buff=0.1)
        self.play(Write(fail_text), run_time=1)
        self.wait(2)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 12.932
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
