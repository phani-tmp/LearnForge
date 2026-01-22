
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
                The error log indicates a Docker connectivity issue ("Cannot connect to the Docker daemon"), which is an environment problem. However, looking at the code, there is a specific Manim coding error: SemiCircle is not a standard class in the main namespace of Manim v0.18.1 (it should be an Arc or Sector).
        Here is the fixed code with SemiCircle replaced by a filled Arc and the cleanup animations adjusted to avoid redundancy.
                # Scene 1: Introduction - Tastes and Differences (Sour vs Soapy) - Part 1
                # Total Duration: ~24 seconds
                # 1. VISUALIZATION OF TASTE (Student Face)
                # Create a simple geometric face
                face = Circle(radius=2, color=WHITE, fill_opacity=0)
                left_eye = Circle(radius=0.15, color=WHITE, fill_opacity=1).move_to(face.get_center() + 0.6 * LEFT + 0.5 * UP)
                right_eye = Circle(radius=0.15, color=WHITE, fill_opacity=1).move_to(face.get_center() + 0.6 * RIGHT + 0.5 * UP)
                smile = Arc(radius=1.0, start_angle=PI + 0.5, angle=PI - 1.0, color=WHITE).move_to(face.get_center() + 0.5 * DOWN)
                student_face = VGroup(face, left_eye, right_eye, smile)
                student_face.move_to(LEFT * 3)
                # Lemon Object
                lemon_body = Ellipse(width=1.0, height=0.8, color=YELLOW, fill_opacity=1)
                lemon_tip_l = Triangle(color=YELLOW, fill_opacity=1).scale(0.15).rotate(90 * DEGREES).next_to(lemon_body, LEFT, buff=-0.1)
                lemon_tip_r = Triangle(color=YELLOW, fill_opacity=1).scale(0.15).rotate(-90 * DEGREES).next_to(lemon_body, RIGHT, buff=-0.1)
                lemon = VGroup(lemon_body, lemon_tip_l, lemon_tip_r).move_to(RIGHT * 4)
                lemon_label = Text("Lemon (Nimmakaya)", font_size=24, color=YELLOW).next_to(lemon, DOWN)
                # Animation: Intro
                self.play(Create(student_face), run_time=1.5, rate_func=smooth)
                self.play(FadeIn(lemon), Write(lemon_label), run_time=1.5, rate_func=smooth)
                self.wait(1)
                # Animation: Eating the lemon
                self.play(
                    lemon.animate.move_to(student_face.get_center() + DOWN * 0.5).scale(0.5),
                    FadeOut(lemon_label),
                    run_time=1.5,
                    rate_func=linear
                )
                # Reaction: Sour Face
                # Create the "Sour" features
                sour_eye_l = Line(start=UL, end=DR).scale(0.2).move_to(left_eye.get_center())
                sour_eye_l_2 = Line(start=UR, end=DL).scale(0.2).move_to(left_eye.get_center())
                sour_left_eye_group = VGroup(sour_eye_l, sour_eye_l_2)
                sour_eye_r = Line(start=UL, end=DR).scale(0.2).move_to(right_eye.get_center())
                sour_eye_r_2 = Line(start=UR, end=DL).scale(0.2).move_to(right_eye.get_center())
                sour_right_eye_group = VGroup(sour_eye_r, sour_eye_r_2)
                # Zigzag mouth for sourness
                sour_mouth = VGroup()
                prev_point = smile.get_start()
                for i in range(6):
                    new_point = prev_point + RIGHT * 0.3 + (UP * 0.2 if i % 2 == 0 else DOWN * 0.2)
                    sour_mouth.add(Line(prev_point, new_point, color=YELLOW))
                    prev_point = new_point
                sour_mouth.move_to(smile.get_center())
                # Execute Transformation to Sour Face
                self.play(
                    ReplacementTransform(left_eye, sour_left_eye_group),
                    ReplacementTransform(right_eye, sour_right_eye_group),
                    ReplacementTransform(smile, sour_mouth),
                    lemon.animate.set_opacity(0), # Lemon disappears into mouth
                    run_time=1.0,
                    rate_func=smooth
                )
                sour_text = Text("SOUR! (Pulla-ga)", color=YELLOW, font_size=36).next_to(student_face, UP)
                self.play(Write(sour_text), run_time=0.5)
                self.wait(1)
                # Clear Scene for Examples
                # Note: student_face elements were transformed, so we fade out the current objects
                self.play(
                    FadeOut(face), FadeOut(sour_left_eye_group), FadeOut(sour_right_eye_group), 
                    FadeOut(sour_mouth), FadeOut(sour_text),
                    run_time=1.0
                )
                # 2. RAPID EXAMPLES
                # Raw Mango (Green Ellipse)
                mango = Ellipse(width=2, height=2.5, color=GREEN, fill_opacity=0.6).move_to(LEFT * 4)
                mango_stem = Line(mango.get_top(), mango.get_top() + UP * 0.3, color=GREEN_E, stroke_width=4)
                mango_group = VGroup(mango, mango_stem)
                mango_text = Text("Raw Mango", font_size=24).next_to(mango_group, DOWN)
                # Tamarind (Curved Brown Line/Shape)
                tamarind_curve = Arc(radius=1.5, start_angle=PI/4, angle=PI/2, color=MAROON, stroke_width=15).move_to(ORIGIN)
                tamarind_text = Text("Tamarind", font_size=24).next_to(tamarind_curve, DOWN)
                # Curd (White Bowl)
                bowl = Arc(radius=1, start_angle=PI, angle=PI, color=WHITE).move_to(RIGHT * 4)
                bowl_top = Line(bowl.get_left(), bowl.get_right(), color=WHITE)
                # Fixed: Replaced SemiCircle with Arc
                curd_fill = Arc(radius=0.9, start_angle=PI, angle=PI, color=WHITE, fill_opacity=0.8).move_to(bowl.get_center() + UP*0.1)
                curd_group = VGroup(bowl, bowl_top, curd_fill)
                curd_text = Text("Curd", font_size=24).next_to(curd_group, DOWN)
                # Show items sequentially
                self.play(FadeIn(mango_group), Write(mango_text), run_time=1.5)
                self.play(FadeIn(tamarind_curve), Write(tamarind_text), run_time=1.5)
                self.play(FadeIn(curd_group), Write(curd_text), run_time=1.5)
                self.wait(1.5)
                # 3. BIG BOLD TEXT OVERLAY (The Science Concept)
                # Clear examples
                self.play(
                    FadeOut(mango_group), FadeOut(mango_text),
                    FadeOut(tamarind_curve), FadeOut(tamarind_text),
                    FadeOut(curd_group), FadeOut(curd_text),
                    run_time=1.0
                )
                # MathTex for the equation concept
                equation = MathTex(r"\text{SOUR}", r"=", r"\text{ACID}")
                equation.scale(2.5)
                equation.set_color_by_tex("SOUR", YELLOW)
                equation.set_color_by_tex("ACID", RED)
                # Telugu/English Subtitle
                subtitle = Text("PULLA = ACID", font_size=48, color=TEAL).next_to(equation, DOWN, buff=0.5)
                # Animate Text
                self.play(Write(equation), run_time=2.0, rate_func=smooth)
                self.play(FadeIn(subtitle, shift=UP), run_time=1.5)
                # Highlight box
                box = SurroundingRectangle(VGroup(equation, subtitle), color=BLUE, buff=0.5)
                self.play(Create(box), run_time=1.0)
                self.wait(2.664) # Adjusting to meet exactly ~24.164s total
        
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
