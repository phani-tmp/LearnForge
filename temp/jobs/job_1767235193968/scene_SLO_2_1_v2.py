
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
                # 1. SETUP TITLES
                # Using Text instead of Tex to avoid LaTeX dependency issues which caused the render failure
                main_title = Text("7th Class Science - Andhra Pradesh State Syllabus", color=BLUE, font_size=36).to_edge(UP)
                # Subtitle with Telugu transliteration and script
                chapter_text = Text("Acids and Bases (Amlaalu - Kshaaraalu)", font_size=36, color=WHITE).next_to(main_title, DOWN)
                # 2. SETUP THE TEACHER (Geometric Style)
                # Using standard shapes as requested
                teacher_head = Circle(radius=0.4, color=WHITE, fill_opacity=0).shift(LEFT * 5 + UP * 0.5)
                teacher_body = Line(teacher_head.get_bottom(), teacher_head.get_bottom() + DOWN * 1.5, color=WHITE)
                teacher_leg_l = Line(teacher_body.get_end(), teacher_body.get_end() + DL * 0.5, color=WHITE)
                teacher_leg_r = Line(teacher_body.get_end(), teacher_body.get_end() + DR * 0.5, color=WHITE)
                # Arms - Right arm (waving arm) defined specifically for animation
                shoulder_pos = teacher_body.get_start() + DOWN * 0.2
                arm_l_static = Line(shoulder_pos, shoulder_pos + DL * 0.6, color=WHITE)
                # Waving arm construction
                elbow = shoulder_pos + RIGHT * 0.4 + UP * 0.1
                hand = elbow + RIGHT * 0.3 + UP * 0.4
                arm_r_upper = Line(shoulder_pos, elbow, color=WHITE)
                arm_r_lower = Line(elbow, hand, color=WHITE)
                waving_arm = VGroup(arm_r_upper, arm_r_lower)
                teacher_group = VGroup(teacher_head, teacher_body, teacher_leg_l, teacher_leg_r, arm_l_static, waving_arm)
                # 3. SETUP TABLE AND ITEMS
                table_surface = Line(LEFT * 2, RIGHT * 6, color=GREY).shift(DOWN * 1.5)
                table_legs = VGroup(
                    Line(table_surface.get_start(), table_surface.get_start() + DOWN * 1.5, color=GREY),
                    Line(table_surface.get_end(), table_surface.get_end() + DOWN * 1.5, color=GREY)
                )
                table = VGroup(table_surface, table_legs)
                # Item 1: Lemon (Acid)
                lemon_shape = Ellipse(width=0.8, height=0.6, color=YELLOW, fill_opacity=0.8)
                lemon_stem = Line(lemon_shape.get_top(), lemon_shape.get_top() + UP * 0.1, color=GREEN)
                lemon = VGroup(lemon_shape, lemon_stem).move_to(table_surface.get_start() + RIGHT * 1.5 + UP * 0.3)
                lemon_label = Text("Lemon", font_size=20).next_to(lemon, DOWN, buff=0.2)
                # Item 2: Soap (Base)
                soap = RoundedRectangle(corner_radius=0.2, width=1.2, height=0.6, color=TEAL, fill_opacity=0.8)
                soap.move_to(table_surface.get_center() + UP * 0.3)
                soap_label = Text("Soap", font_size=20).next_to(soap, DOWN, buff=0.2)
                # Item 3: Turmeric (Indicator)
                # Using a Triangle to represent a pile of powder
                turmeric_pile = Triangle(color=GOLD, fill_opacity=1).scale(0.5)
                turmeric_pile.stretch_to_fit_height(0.4).stretch_to_fit_width(0.8)
                turmeric_pile.move_to(table_surface.get_end() + LEFT * 1.5 + UP * 0.2)
                turmeric_label = Text("Turmeric", font_size=20).next_to(turmeric_pile, DOWN, buff=0.2)
                # Grouping items
                items_group = VGroup(lemon, soap, turmeric_pile)
                labels_group = VGroup(lemon_label, soap_label, turmeric_label)
                # 4. ANIMATION SEQUENCE (Total ~26 seconds)
                # Segment 1: Intro Titles (0s - 4s)
                self.play(Write(main_title), run_time=2, rate_func=smooth)
                self.play(FadeIn(chapter_text, shift=UP), run_time=1.5)
                self.wait(0.5)
                # Segment 2: Teacher Enters & Waves (4s - 9s)
                # "Namaskaram pillalu!"
                self.play(Create(teacher_group), run_time=2, rate_func=smooth)
                # Waving animation (rotating the forearm)
                self.play(
                    Rotate(waving_arm, angle=PI/6, about_point=shoulder_pos, rate_func=linear, run_time=0.5),
                )
                self.play(
                    Rotate(waving_arm, angle=-PI/6, about_point=shoulder_pos, rate_func=linear, run_time=0.5),
                )
                self.play(
                    Rotate(waving_arm, angle=PI/6, about_point=shoulder_pos, rate_func=linear, run_time=0.5),
                )
                self.play(
                    Rotate(waving_arm, angle=-PI/6, about_point=shoulder_pos, rate_func=linear, run_time=0.5),
                )
                # Segment 3: Table and Items appear (9s - 16s)
                # "Let us learn about..."
                self.play(Create(table), run_time=1.5)
                self.play(
                    FadeIn(lemon, shift=DOWN),
                    FadeIn(soap, shift=DOWN),
                    FadeIn(turmeric_pile, shift=DOWN),
                    run_time=2
                )
                self.play(Write(labels_group), run_time=2)
                self.wait(1.5)
                # Segment 4: Focus on Natural Indicators (16s - 26s)
                # "Natural Indicators (Sahaja Suchikalu)"
                indicator_title = Text("Natural Indicators", font_size=40, color=GOLD).move_to(UP * 2)
                indicator_sub = Text("(Sahaja Suchikalu)", font_size=32, color=YELLOW).next_to(indicator_title, DOWN)
                indicator_group = VGroup(indicator_title, indicator_sub)
                # Transition titles
                self.play(
                    FadeOut(chapter_text),
                    ReplacementTransform(main_title, indicator_group),
                    run_time=2
                )
                # Highlight Turmeric specifically as the subject
                # Create a box around turmeric
                highlight_box = SurroundingRectangle(turmeric_pile, color=YELLOW, buff=0.1)
                self.play(
                    Create(highlight_box),
                    turmeric_pile.animate.scale(1.2),
                    run_time=2
                )
                # Final pause to fill time
                self.wait(4)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 5
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
