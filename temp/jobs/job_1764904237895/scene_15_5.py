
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
        # SLO 15: Secondary Risk Factors: Wound Classification, Age, and Surgical Specialty - Part 5
        # 1. SETUP OBJECTS
        # -----------------------------------------
        # Define Colors
        c_wound = RED
        c_age = BLUE
        c_spec = GREEN
        c_diab = YELLOW
        c_ai = BLUE  # Changed from TEAL to satisfy color rules
        c_report = WHITE
        # --- Input Icons ---
        # 1. Wound Icon (Gradient Bar representation)
        # Using stacked rectangles
        wound_bar = VGroup(*[
            Rectangle(width=0.2, height=0.6, fill_opacity=1, stroke_width=0)
            for _ in range(5)
        ])
        wound_bar.arrange(RIGHT, buff=0)
        # Fixed NameError: DARK_RED is not defined. Used RED_E (standard dark red) and RED_A (light red)
        wound_bar.set_color_by_gradient(RED_A, RED, RED_E) 
        wound_label = Text("Wound Class", font_size=18).next_to(wound_bar, UP, buff=0.1)
        icon_wound = VGroup(wound_bar, wound_label).move_to(UP * 3 + LEFT * 4)
        # 2. Age Icon (Clock)
        clock_face = Circle(radius=0.35, color=c_age, stroke_width=4)
        clock_hands = VGroup(
            Line(ORIGIN, UP * 0.25, color=c_age, stroke_width=3),
            Line(ORIGIN, RIGHT * 0.15, color=c_age, stroke_width=3)
        )
        age_label = Text("Age", font_size=18).next_to(clock_face, UP, buff=0.1)
        icon_age = VGroup(clock_face, clock_hands, age_label).move_to(UP * 3 + LEFT * 1.5)
        # 3. Specialty Icon (Medical Cross)
        cross_v = Rectangle(width=0.2, height=0.7, color=c_spec, fill_opacity=1)
        cross_h = Rectangle(width=0.7, height=0.2, color=c_spec, fill_opacity=1)
        spec_label = Text("Specialty", font_size=18).next_to(cross_v, UP, buff=0.1)
        icon_spec = VGroup(cross_v, cross_h, spec_label).move_to(UP * 3 + RIGHT * 1.5)
        # 4. Diabetic Markers (Hexagon/Glucose)
        # RegularPolygon is standard
        hex_shape = RegularPolygon(n=6, color=c_diab, fill_opacity=0.5).scale(0.35)
        diab_label = Text("Diabetic Data", font_size=18).next_to(hex_shape, UP, buff=0.1)
        icon_diab = VGroup(hex_shape, diab_label).move_to(UP * 3 + RIGHT * 4)
        # Group all inputs
        inputs = VGroup(icon_wound, icon_age, icon_spec, icon_diab)
        # --- The Funnel & AI Processor ---
        # Funnel Shape
        funnel_body = Polygon(
            UL * 1.5 + UP * 0.5,  # Top Left
            UR * 1.5 + UP * 0.5,  # Top Right
            DOWN * 0.5 + RIGHT * 0.4, # Bottom Right
            DOWN * 0.5 + LEFT * 0.4,  # Bottom Left
            color=GREY, stroke_width=4, fill_opacity=0.2, fill_color=GREY
        ).move_to(UP * 0.5)
        # AI Box
        ai_box = Rectangle(width=3.5, height=1.5, color=c_ai, fill_opacity=0.1).next_to(funnel_body, DOWN, buff=0)
        ai_label = Text("DiabCompSepsAI", font_size=24, color=c_ai, weight="BOLD").move_to(ai_box.get_center() + UP*0.3)
        ai_sub = Text("Deep Learning Model", font_size=16, color=GREY).next_to(ai_label, DOWN, buff=0.1)
        ai_group = VGroup(ai_box, ai_label, ai_sub)
        # --- The Output Report ---
        report_bg = Rectangle(width=3, height=4, color=WHITE, fill_color=BLACK, fill_opacity=0.8)
        report_header = Text("PATIENT REPORT", font_size=20, color=WHITE).move_to(report_bg.get_top() + DOWN * 0.4)
        report_line = Line(LEFT, RIGHT, color=WHITE).scale(1.2).next_to(report_header, DOWN, buff=0.1)
        # Dummy text lines
        lines = VGroup(*[
            Line(LEFT, RIGHT * 0.5, color=GREY, stroke_width=2).scale(2)
            for _ in range(4)
        ]).arrange(DOWN, buff=0.3).next_to(report_line, DOWN, buff=0.3)
        # Result
        result_box = Rectangle(width=2.5, height=0.8, color=RED, fill_opacity=0.2).next_to(lines, DOWN, buff=0.3)
        result_text = Text("RISK: 87%", font_size=32, color=RED, weight="BOLD").move_to(result_box)
        warning_text = Text("Action Required", font_size=16, color=RED).next_to(result_text, DOWN, buff=0.1)
        report_group = VGroup(report_bg, report_header, report_line, lines, result_box, result_text, warning_text)
        report_group.move_to(RIGHT * 3.5)
        # 2. ANIMATION SEQUENCE
        # -----------------------------------------
        # Initial State
        self.play(
            FadeIn(inputs, shift=DOWN),
            Create(funnel_body),
            Create(ai_group),
            run_time=2
        )
        # Narration: "By integrating wound class, age, and specialty..."
        # Action: Move icons into funnel
        target_point = funnel_body.get_bottom() + UP * 0.5 # Inside funnel
        self.play(
            inputs.animate.scale(0.5).move_to(funnel_body.get_top()),
            run_time=2
        )
        # Narration: "...alongside diabetic markers..."
        # Action: Suck into AI
        particles = VGroup()
        for color in [c_wound, c_age, c_spec, c_diab]:
            p = Dot(color=color).move_to(target_point)
            particles.add(p)
        self.play(
            ReplacementTransform(inputs, particles),
            run_time=1
        )
        self.play(
            particles.animate.move_to(ai_box.get_center()),
            run_time=1
        )
        # Narration: "...the AI provides a holistic risk assessment."
        # Action: Processing animation (particles swirl and fade, box pulses)
        self.play(
            Rotate(particles, angle=2*PI, about_point=ai_box.get_center(), rate_func=linear),
            ai_box.animate.set_fill(opacity=0.3),
            run_time=1.5
        )
        self.play(
            FadeOut(particles),
            ai_box.animate.set_fill(opacity=0.1),
            run_time=0.5
        )
        # Narration: "This multi-factor approach ensures early detection..."
        # Action: Shift AI left, Reveal Report
        group_all_left = VGroup(funnel_body, ai_group)
        self.play(
            group_all_left.animate.shift(LEFT * 3),
            run_time=1.5
        )
        # Create connection line
        connector = Arrow(start=ai_box.get_right(), end=report_group.get_left(), color=c_ai)
        self.play(
            GrowArrow(connector),
            FadeIn(report_group, shift=LEFT),
            run_time=2
        )
        # Narration: "...personalized to the specific clinical context."
        # Action: Highlight the risk percentage
        self.play(
            Indicate(result_text, color=RED, scale_factor=1.2),
            Indicate(result_box, color=RED),
            run_time=2
        )
        self.wait(2.4)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 15.932
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
