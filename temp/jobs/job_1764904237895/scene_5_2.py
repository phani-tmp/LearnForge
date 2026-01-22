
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
        # Scene: SLO 5: Dataset Composition: Demographics, Clinical Markers, and Surgical Details - Part 2
        # Duration: ~12.5 seconds
        # Create the main VGroup for the card
        card_group = VGroup()
        # 1. VISUAL SETUP: Patient Profile Card
        # Card Background and Border
        card_width = 5
        card_height = 6
        card_bg = RoundedRectangle(
            corner_radius=0.3, 
            height=card_height, 
            width=card_width, 
            fill_color=BLACK, 
            fill_opacity=0.8, 
            stroke_color=BLUE
        )
        # Card Header / Title
        header_line = Line(
            start=card_bg.get_corner(UL) + RIGHT * 0.2 + DOWN * 1.2,
            end=card_bg.get_corner(UR) + LEFT * 0.2 + DOWN * 1.2,
            color=BLUE_E
        )
        # Profile Icon (Abstract Geometric Representation)
        head = Circle(radius=0.4, color=WHITE, fill_opacity=0.2).move_to(card_bg.get_top() + DOWN * 1.5)
        shoulders = Arc(radius=0.6, start_angle=PI, angle=PI, color=WHITE).next_to(head, DOWN, buff=0.1)
        profile_icon = VGroup(head, shoulders)
        # Text Placeholders (Using Text, NOT Text)
        # Font settings
        label_font_size = 28
        val_font_size = 28
        text_color = GREY_A
        highlight_color = YELLOW
        # Field 1: Age
        lbl_age = Text("Age:", font_size=label_font_size, color=text_color)
        val_age = Text("58", font_size=val_font_size, color=highlight_color)
        row_age = VGroup(lbl_age, val_age).arrange(RIGHT, buff=0.2)
        # Field 2: Gender
        lbl_gender = Text("Gender:", font_size=label_font_size, color=text_color)
        val_gender = Text("Female", font_size=val_font_size, color=highlight_color)
        row_gender = VGroup(lbl_gender, val_gender).arrange(RIGHT, buff=0.2)
        # Field 3: BMI
        lbl_bmi = Text("BMI:", font_size=label_font_size, color=text_color)
        val_bmi = Text("27.4", font_size=val_font_size, color=GREEN) # Green for this context
        row_bmi = VGroup(lbl_bmi, val_bmi).arrange(RIGHT, buff=0.2)
        # Group text rows and position inside card
        text_block = VGroup(row_age, row_gender, row_bmi).arrange(DOWN, buff=0.6, aligned_edge=LEFT)
        text_block.next_to(header_line, DOWN, buff=0.8)
        # 2. VISUAL SETUP: The Scale Icon
        # Constructed geometrically
        fulcrum = Triangle(color=BLUE_C, fill_opacity=1).scale(0.3)
        beam = Line(LEFT*1.5, RIGHT*1.5, color=WHITE, stroke_width=4)
        beam.next_to(fulcrum.get_top(), UP, buff=0)
        # Left Pan
        l_string = Line(beam.get_left(), beam.get_left() + DOWN*1, color=GREY)
        l_pan = Arc(radius=0.4, start_angle=PI, angle=PI, color=WHITE).next_to(l_string, DOWN, buff=0)
        l_group = VGroup(l_string, l_pan)
        # Right Pan
        r_string = Line(beam.get_right(), beam.get_right() + DOWN*1, color=GREY)
        r_pan = Arc(radius=0.4, start_angle=PI, angle=PI, color=WHITE).next_to(r_string, DOWN, buff=0)
        r_group = VGroup(r_string, r_pan)
        scale_assembly = VGroup(fulcrum, beam, l_group, r_group).move_to(RIGHT * 3.5 + DOWN * 1)
        scale_assembly.scale(0.7)
        # ANIMATION SEQUENCE
        # 0-2s: Card Entry ("The first layer of data composition involves core demographics.")
        self.play(
            Create(card_bg),
            FadeIn(profile_icon),
            Create(header_line),
            run_time=2
        )
        # 2-5s: Text Fields ("The model ingests static variables such as patient age, gender...")
        self.play(
            Write(row_age),
            run_time=1.5
        )
        self.play(
            Write(row_gender),
            run_time=1.5
        )
        # 5-8s: BMI and Scale Entry ("...and Body Mass Index to establish baseline risk profiles.")
        self.play(
            Write(row_bmi),
            FadeIn(scale_assembly, shift=LEFT),
            run_time=2
        )
        # 8-11s: Scale Tipping Animation
        # We want the beam to rotate, left pan goes down, right pan goes up
        # We calculate target positions
        tilt_angle = 15 * DEGREES
        self.play(
            Rotate(beam, angle=tilt_angle, about_point=beam.get_center()),
            # Move left pan down
            l_group.animate.shift(DOWN * 0.3),
            # Move right pan up
            r_group.animate.shift(UP * 0.3),
            # Highlight BMI text to show connection
            val_bmi.animate.scale(1.2).set_color(RED),
            run_time=3
        )
        # 11-12.5s: Hold and final subtle pulse
        risk_label = Text("Risk Profile: ESTABLISHED", font_size=20, color=RED)
        risk_label.next_to(scale_assembly, UP, buff=0.2)
        self.play(
            FadeIn(risk_label),
            Flash(val_bmi, color=RED, line_length=0.2),
            run_time=1.4
        )
        self.wait(0.1)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 12.476
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
