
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
        # 1. Setup Tablet Visuals
        # Tablet Frame
        tablet_frame = RoundedRectangle(corner_radius=0.4, height=7.5, width=5.5, color=GREY_C, fill_color=GREY_E, fill_opacity=1)
        tablet_screen = RoundedRectangle(corner_radius=0.1, height=6.5, width=5.0, color=BLACK, fill_color=BLACK, fill_opacity=1)
        tablet_btn = Circle(radius=0.15, color=GREY_C, stroke_width=2).next_to(tablet_screen, DOWN, buff=0.15)
        tablet = VGroup(tablet_frame, tablet_screen, tablet_btn)
        # 2. UI Layout Elements
        # Header
        header_text = Text("Diabetes Risk Model", font_size=24, color=BLUE_C).move_to(tablet_screen.get_top() + DOWN * 0.5)
        header_line = Line(start=LEFT, end=RIGHT, color=BLUE_C, stroke_width=2).scale(2).next_to(header_text, DOWN, buff=0.1)
        # Dropdown Section
        dd_label = Text("Surgery / Condition", font_size=16, color=WHITE).next_to(header_line, DOWN, buff=0.4).align_to(tablet_screen.get_left() + RIGHT*0.4, LEFT)
        dd_box = Rectangle(height=0.5, width=4.2, color=GREY_B, stroke_width=1).next_to(dd_label, DOWN, buff=0.1).align_to(dd_label, LEFT)
        dd_arrow = Triangle(color=WHITE, fill_opacity=1).scale(0.1).rotate(PI).move_to(dd_box.get_right() + LEFT*0.2)
        dd_text_placeholder = Text("Select...", font_size=16, color=GREY_B).move_to(dd_box.get_left() + RIGHT*0.5)
        # Dropdown Menu (Hidden initially)
        menu_bg = Rectangle(height=1.0, width=4.2, color=BLUE_E, fill_color=BLACK, fill_opacity=0.9).next_to(dd_box, DOWN, buff=0)
        menu_opt1 = Text("Type 2 Diabetes", font_size=16, color=WHITE).move_to(menu_bg)
        menu_group = VGroup(menu_bg, menu_opt1)
        # Slider Section (HbA1c)
        slider_label = Text("HbA1c Level (%)", font_size=16, color=WHITE).next_to(dd_box, DOWN, buff=0.6).align_to(dd_label, LEFT)
        # Fixed: Removed invalid 'length' keyword argument. Used .set_length() instead.
        slider_track = Line(start=LEFT, end=RIGHT, color=GREY).set_length(3.5).next_to(slider_label, DOWN, buff=0.25).align_to(slider_label, LEFT)
        slider_knob = Dot(color=BLUE, radius=0.12).move_to(slider_track.get_left())
        slider_val_text = Text("4.0", font_size=16, color=YELLOW).next_to(slider_track, RIGHT, buff=0.2)
        # Input Fields (Age & BMI)
        # Arrange horizontally
        age_label = Text("Age", font_size=16, color=WHITE).next_to(slider_track, DOWN, buff=0.6).align_to(slider_track, LEFT)
        age_box = Rectangle(height=0.5, width=1.0, color=GREY_B, stroke_width=1).next_to(age_label, RIGHT, buff=0.2)
        age_val = Text("54", font_size=16, color=WHITE).move_to(age_box)
        bmi_label = Text("BMI", font_size=16, color=WHITE).next_to(age_box, RIGHT, buff=0.4)
        bmi_box = Rectangle(height=0.5, width=1.0, color=GREY_B, stroke_width=1).next_to(bmi_label, RIGHT, buff=0.2)
        bmi_val = Text("29.4", font_size=16, color=WHITE).move_to(bmi_box)
        # Cursor
        cursor = Arrow(start=ORIGIN, end=UL*1.5, color=RED_E, stroke_width=4, max_tip_length_to_length_ratio=0.3).scale(0.25)
        # Position cursor off-screen initially
        cursor.move_to(DR * 3)
        # Grouping for initial fade in
        ui_static = VGroup(header_text, header_line, dd_label, dd_box, dd_arrow, dd_text_placeholder, slider_label, slider_track, slider_knob, slider_val_text, age_label, age_box, bmi_label, bmi_box)
        # ANIMATION SEQUENCE (Total ~17s)
        # 1. Intro (2s)
        self.play(DrawBorderThenFill(tablet), run_time=1.5)
        self.play(FadeIn(ui_static), run_time=0.5)
        # 2. Dropdown Interaction (5s)
        # Move cursor to dropdown
        self.play(cursor.animate.move_to(dd_box.get_center() + DR*0.2), run_time=1)
        # Click effect
        self.play(
            dd_box.animate.set_fill(GREY_D, opacity=0.5),
            rate_func=there_and_back, run_time=0.3
        )
        # Show menu
        self.play(FadeIn(menu_group), run_time=0.3)
        # Move cursor to option
        self.play(cursor.animate.move_to(menu_opt1.get_center() + DR*0.2), run_time=0.8)
        # Click option
        self.play(
            menu_opt1.animate.set_color(YELLOW),
            rate_func=there_and_back, run_time=0.3
        )
        # Update dropdown text and close menu
        dd_text_final = Text("Type 2 Diabetes", font_size=16, color=WHITE).move_to(dd_text_placeholder)
        self.play(
            FadeOut(menu_group),
            ReplacementTransform(dd_text_placeholder, dd_text_final),
            run_time=0.5
        )
        self.wait(0.5)
        # 3. Slider Interaction (4.5s)
        # Move cursor to knob
        self.play(cursor.animate.move_to(slider_knob.get_center() + DR*0.2), run_time=1)
        # Drag knob
        target_val = 7.2
        # Calculate position for 7.2 (assuming range 4.0 to 10.0 for visual sake)
        # Let's just move it to 60% of the line
        target_pos = slider_track.point_from_proportion(0.6)
        # Create a changing decimal effect manually
        new_slider_val = Text("7.2", font_size=16, color=YELLOW).move_to(slider_val_text)
        self.play(
            cursor.animate.move_to(target_pos + DR*0.2),
            slider_knob.animate.move_to(target_pos),
            # Simple transform for text to avoid LaTeX dependency
            Transform(slider_val_text, new_slider_val),
            run_time=2
        )
        self.wait(0.5)
        # 4. Text Inputs (Age & BMI) (5s)
        # Move to Age
        self.play(cursor.animate.move_to(age_box.get_center() + DR*0.3), run_time=1)
        self.play(
            age_box.animate.set_stroke(BLUE), # Focus highlight
            Write(age_val),
            run_time=0.8
        )
        # Move to BMI
        self.play(
            age_box.animate.set_stroke(GREY_B), # Unfocus
            cursor.animate.move_to(bmi_box.get_center() + DR*0.3),
            run_time=1
        )
        self.play(
            bmi_box.animate.set_stroke(BLUE), # Focus highlight
            Write(bmi_val),
            run_time=0.8
        )
        # Final pause to fill time
        self.play(FadeOut(cursor), bmi_box.animate.set_stroke(GREY_B), run_time=1)
        self.wait(1)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 17.228
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
