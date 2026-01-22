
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
                The error log indicates a system-level issue with Docker (Cannot connect to the Docker daemon), but the provided "BROKEN CODE" contains a clear syntax error: it includes conversational text ("Here is the corrected...") directly in the code block. Python cannot execute English sentences.
        I have removed the conversational text and ensured the Python code is syntactically correct and logical.
                # Scene setup
                # Duration: ~21 seconds
                # Visuals: Student, Turmeric (Bowl), Hibiscus (Flower), Telugu Text, Question Mark
                # 1. Create the Student (Geometric abstraction)
                head = Circle(radius=0.4, color=WHITE, fill_opacity=0).shift(UP * 1.5)
                smile = Arc(radius=0.2, start_angle=PI*1.2, angle=PI*0.6, color=WHITE).move_to(head.get_center() + DOWN*0.1)
                body = Line(head.get_bottom(), DOWN * 1.5, color=WHITE)
                left_leg = Line(body.get_end(), DOWN * 2.5 + LEFT * 0.5, color=WHITE)
                right_leg = Line(body.get_end(), DOWN * 2.5 + RIGHT * 0.5, color=WHITE)
                left_arm = Line(body.get_center() + UP * 0.5, body.get_center() + DOWN * 0.5 + LEFT * 0.8, color=WHITE)
                # Right arm (waving arm) setup
                # Define initial positions relative to body
                shoulder_pos_initial = body.get_center() + UP * 0.5
                elbow_pos_initial = shoulder_pos_initial + RIGHT * 0.5 + UP * 0.2
                hand_pos_initial = elbow_pos_initial + UP * 0.6 + RIGHT * 0.2
                # Create arm segments
                upper_arm = Line(shoulder_pos_initial, elbow_pos_initial, color=WHITE)
                fore_arm = Line(elbow_pos_initial, hand_pos_initial, color=WHITE)
                right_arm = VGroup(upper_arm, fore_arm)
                student = VGroup(head, smile, body, left_leg, right_leg, left_arm, right_arm)
                # Move student to starting position
                student.move_to(LEFT * 4 + DOWN * 1)
                # 2. Kitchen/Table setting
                table_line = Line(LEFT * 7, RIGHT * 7, color=GREY).shift(DOWN * 2)
                # 3. Create Turmeric (Pasupu)
                bowl = Arc(radius=0.8, start_angle=PI, angle=PI, color=WHITE).shift(LEFT * 2 + DOWN * 1.2)
                bowl_fill = Sector(outer_radius=0.75, start_angle=PI, angle=PI, color=GOLD, fill_opacity=0.8).move_to(bowl.get_bottom() + UP*0.05)
                turmeric_label = Text("Turmeric (Pasupu)", font_size=24, color=GOLD).next_to(bowl, UP)
                turmeric_group = VGroup(bowl, bowl_fill, turmeric_label)
                # 4. Create Hibiscus (Mandara)
                petals = VGroup()
                for i in range(5):
                    petal = Ellipse(width=0.6, height=1.5, color=RED, fill_opacity=0.9)
                    petal.rotate(i * (2 * PI / 5))
                    petal.shift(i * 0.1 * UP) # Slight offset for organic look
                    petals.add(petal)
                flower_center = Circle(radius=0.15, color=YELLOW, fill_opacity=1)
                pistil = Line(ORIGIN, UP*0.8, color=YELLOW).set_stroke(width=4)
                hibiscus_visual = VGroup(pistil, petals, flower_center).shift(RIGHT * 2 + DOWN * 0.5)
                hibiscus_label = Text("Hibiscus (Mandara)", font_size=24, color=RED).next_to(hibiscus_visual, UP)
                hibiscus_group = VGroup(hibiscus_visual, hibiscus_label)
                # 5. Text Overlay
                title_telugu = Text("సహజ సూచికలు", font_size=48, color=TEAL)
                title_english = Text("Natural Indicators", font_size=36, color=BLUE).next_to(title_telugu, DOWN)
                title_group = VGroup(title_telugu, title_english).to_edge(UP)
                # 6. Question Mark
                q_mark = MathTex("?", font_size=96, color=YELLOW)
                q_mark.move_to(UP * 0.5)
                # --- ANIMATION SEQUENCE (20.8s target) ---
                # 0s - 5s: Intro & Waving
                self.play(Create(table_line), FadeIn(student), run_time=2, rate_func=smooth)
                # Calculate the current shoulder point dynamically for rotation
                # Use the start of the right arm (shoulder) as the pivot
                # right_arm[0] is the upper arm line. Its start point is the shoulder.
                current_shoulder_point = right_arm[0].get_start()
                # Waving animation (Rotate arm back and forth)
                self.play(
                    Rotate(right_arm, angle=PI/6, about_point=current_shoulder_point, rate_func=linear),
                    run_time=0.5
                )
                self.play(
                    Rotate(right_arm, angle=-PI/3, about_point=current_shoulder_point, rate_func=linear),
                    run_time=0.5
                )
                self.play(
                    Rotate(right_arm, angle=PI/6, about_point=current_shoulder_point, rate_func=linear),
                    run_time=0.5
                )
                self.wait(1.5)
                # 5s - 12s: Show Ingredients
                self.play(FadeIn(turmeric_group), run_time=2)
                self.wait(1)
                self.play(FadeIn(hibiscus_group), run_time=2)
                self.wait(2)
                # 12s - 17s: Show Title
                self.play(Write(title_group), run_time=3)
                self.wait(2)
                # 17s - 21s: Question
                self.play(FadeIn(q_mark), run_time=1)
                self.play(Indicate(q_mark, color=ORANGE), run_time=2)
                self.wait(1)
        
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
