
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
        # 1. Setup Scene Elements
        # Left Side: Raw Spreadsheet Data
        # Creating a grid of raw numbers to represent complex medical data
        raw_data_values = [
            "HR: 110", "BP: 90/60", "WBC: 12.5",
            "Temp: 38.2", "Lac: 2.1", "CRP: 45",
            "O2: 94%", "RR: 22", "Glu: 140",
            "Plt: 150", "Cr: 1.1", "INR: 1.2"
        ]
        data_texts = VGroup()
        for val in raw_data_values:
            data_texts.add(Text(val, font_size=20, color=GREY_B))
        data_texts.arrange_in_grid(rows=4, cols=3, buff=0.5)
        data_texts.move_to(LEFT * 3.5)
        # Grid lines to simulate spreadsheet
        h_lines = VGroup()
        v_lines = VGroup()
        # Create simple grid lines based on the text positions
        grid_box = SurroundingRectangle(data_texts, color=GREY, buff=0.2)
        data_label = Text("Raw Patient Data", font_size=24, color=BLUE_B).next_to(grid_box, UP)
        left_group = VGroup(grid_box, data_texts, data_label)
        # Right Side: Clinician's Tablet
        tablet_frame = RoundedRectangle(corner_radius=0.3, height=5, width=3.5, color=WHITE, stroke_width=4)
        tablet_frame.set_fill(color=GREY_E, opacity=1)
        tablet_frame.move_to(RIGHT * 3.5)
        tablet_screen_border = RoundedRectangle(corner_radius=0.1, height=4.5, width=3.1, color=BLACK)
        tablet_screen_border.move_to(tablet_frame.get_center())
        # Tablet Content (Actionable Insights)
        app_header = Text("Risk Assessment", font_size=22, color=WHITE).move_to(tablet_screen_border.get_top() + DOWN * 0.5)
        header_line = Line(LEFT, RIGHT, color=WHITE, stroke_width=1).scale(1.2).next_to(app_header, DOWN, buff=0.1)
        insight_1 = Text("Sepsis Risk: LOW", font_size=20, color=GREEN).next_to(header_line, DOWN, buff=0.4)
        insight_2 = Text("Wound Risk: HIGH", font_size=20, color=RED).next_to(insight_1, DOWN, buff=0.3)
        insight_action = Text("Action: Monitor Site", font_size=16, color=YELLOW).next_to(insight_2, DOWN, buff=0.1)
        tablet_content = VGroup(app_header, header_line, insight_1, insight_2, insight_action)
        # Processing Arrow
        process_arrow = Arrow(start=grid_box.get_right(), end=tablet_frame.get_left(), buff=0.5, color=BLUE)
        process_text = Text("AI Analysis", font_size=18, color=BLUE).next_to(process_arrow, UP, buff=0.1)
        # Safety Indicator (Appears later)
        safety_shield = Text("🛡", font_size=36, color=GREEN_B).move_to(tablet_frame.get_bottom() + UP * 1)
        safety_msg = Text("Patient Safety\nIncreased", font_size=16, color=GREEN_A, line_spacing=1).next_to(safety_shield, DOWN, buff=0.1)
        # Ensure safety message stays within tablet frame visually
        safety_msg.move_to(tablet_frame.get_bottom() + UP * 0.6)
        safety_shield.next_to(safety_msg, UP, buff=0.1)
        safety_group = VGroup(safety_shield, safety_msg)
        # 2. Animation Sequence (Total ~10.5 seconds)
        # T=0.0s: Fade in Left Data
        self.play(
            FadeIn(left_group, shift=RIGHT),
            run_time=1.5
        )
        # T=1.5s: AI Processing Flow
        self.play(
            GrowArrow(process_arrow),
            Write(process_text),
            FadeIn(tablet_frame, shift=LEFT),
            run_time=1.5
        )
        # T=3.0s: Data transformation
        # Create a copy of data to transform into insights
        data_copy = data_texts.copy()
        self.play(
            Transform(data_copy, tablet_content),
            run_time=2.0
        )
        self.remove(data_copy)
        self.add(tablet_content)
        # T=5.0s: Emphasize the insights
        self.play(
            Indicate(insight_1, color=GREEN_A, scale_factor=1.2),
            run_time=1.0
        )
        self.play(
            Indicate(insight_2, color=RED_A, scale_factor=1.2),
            Indicate(insight_action, color=YELLOW_A),
            run_time=1.0
        )
        # T=7.0s: Safety Indicator appears
        self.play(
            FadeIn(safety_group, scale=0.5),
            tablet_content.animate.shift(UP * 0.5), # Make room
            run_time=1.0
        )
        # T=8.0s: Glowing effect for safety
        # Create a glowing ring effect
        glow_ring = Circle(radius=0.6, color=GREEN, stroke_width=4).move_to(safety_shield)
        glow_ring.set_opacity(0.5)
        self.play(
            Create(glow_ring),
            Flash(safety_shield, color=GREEN, line_length=0.2, num_lines=8),
            run_time=1.0
        )
        self.play(
            FadeOut(glow_ring),
            safety_group.animate.scale(1.1),
            run_time=1.0
        )
        # Padding to reach ~10.5s
        self.wait(0.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 10.508
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
