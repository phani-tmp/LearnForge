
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
                The error log provided seems to be an infrastructure error masking the actual syntax error in the Python code. The code contains a typo in the class name SurroundingRectangleangle (extra "angle" at the end). It should be SurroundingRectangle.
        Here is the corrected code:
                # Scene 4: Future Planning: The Multi-Token Prediction (MTP) Training Objective - Part 1
                # 1. SETUP VISUALS
                # Background color is default black
                title = Text("Standard Approach: Next Token Prediction", font_size=36).to_edge(UP)
                # Create the Path
                path_line = Line(start=LEFT * 7, end=RIGHT * 7, color=WHITE).shift(DOWN * 2)
                path_ticks = VGroup(*[
                    Line(DOWN * 0.1, UP * 0.1).move_to(path_line.get_start() + RIGHT * i)
                    for i in range(15)
                ]).set_color(GREY)
                path_group = VGroup(path_line, path_ticks)
                # Create the Fog (A gradient of rectangles to simulate density)
                fog_group = VGroup()
                for i in range(15):
                    alpha = (i / 15) * 0.9  # Increasing opacity
                    fog_slice = Rectangle(height=6, width=1)
                    fog_slice.set_fill(GREY, opacity=alpha).set_stroke(width=0)
                    fog_slice.move_to(LEFT * 2 + RIGHT * i * 0.8 + UP * 1)
                    fog_group.add(fog_slice)
                # Create the Robot (Geometric Style)
                robo_head = Square(side_length=0.6).set_fill(TEAL, 1).set_stroke(WHITE, 2)
                robo_eye = Circle(radius=0.1).set_fill(WHITE, 1).move_to(robo_head.get_center() + RIGHT * 0.15 + UP * 0.1)
                robo_body = Rectangle(height=0.8, width=0.5).set_fill(TEAL_E, 1).set_stroke(WHITE, 2).next_to(robo_head, DOWN, buff=0)
                robo_arm = Line(robo_body.get_center() + UP * 0.2, robo_body.get_center() + RIGHT * 0.6 + DOWN * 0.2).set_stroke(WHITE, 4)
                robot = VGroup(robo_head, robo_eye, robo_body, robo_arm).move_to(LEFT * 5 + DOWN * 1.3)
                # Create Flashlight Beam (Cone)
                flashlight_beam = Polygon(
                    robot.get_right() + DOWN * 0.3,  # Origin at hand
                    robot.get_right() + DOWN * 1.5 + RIGHT * 1.5, # Bottom right spread
                    robot.get_right() + DOWN * 1.5 + RIGHT * 0.5, # Bottom left spread
                ).set_fill(YELLOW, 0.4).set_stroke(width=0)
                flashlight_beam.set_z_index(-1) # Behind robot
                # Tokens (Footprints)
                token_1 = MathTex(r"w_t").scale(0.8).move_to(LEFT * 3.5 + DOWN * 1.8)
                token_2 = MathTex(r"w_{t+1}").scale(0.8).move_to(LEFT * 2.0 + DOWN * 1.8)
                token_3 = MathTex(r"w_{t+2}").scale(0.8).move_to(LEFT * 0.5 + DOWN * 1.8)
                # Equation Bubble
                equation = MathTex(r"P(w_{next} | w_{context})").scale(0.7)
                # FIX: Corrected typo 'SurroundingRectangleangle' to 'SurroundingRectangle'
                equation_bg = SurroundingRectangle(equation, color=BLACK, fill_opacity=0.8, buff=0.2)
                equation_group = VGroup(equation_bg, equation).next_to(robo_head, UP, buff=0.5)
                # 2. ANIMATION SEQUENCE
                # Intro: Scene Setup (0s - 4s)
                self.play(Write(title), Create(path_group), run_time=2)
                self.play(FadeIn(fog_group), FadeIn(robot), run_time=2)
                self.wait(0.5)
                # Step 1: The "Look" (4s - 10s)
                # Robot turns on flashlight to see 1 meter ahead
                self.play(FadeIn(flashlight_beam), run_time=0.5)
                self.play(Indicate(flashlight_beam, color=YELLOW), run_time=1.5)
                # Reveal first token
                self.play(FadeIn(token_1, shift=UP * 0.2), run_time=1)
                self.wait(1)
                # Robot "Thinking" (Calculation)
                self.play(FadeIn(equation_group, shift=UP * 0.2), run_time=1)
                self.wait(1)
                # Step 2: The "Move" (10s - 16s)
                # Robot moves to the token, light turns off momentarily
                self.play(
                    FadeOut(equation_group),
                    FadeOut(flashlight_beam),
                    robot.animate.shift(RIGHT * 1.5),
                    rate_func=linear,
                    run_time=2
                )
                self.wait(0.5)
                # Step 3: The Next "Look" (16s - 23s)
                # Update flashlight position
                flashlight_beam.move_to(robot.get_right() + DOWN * 0.9 + RIGHT * 0.5) # Approximate new relative pos
                self.play(FadeIn(flashlight_beam), run_time=0.5)
                self.play(Indicate(flashlight_beam, color=YELLOW), run_time=1.5)
                # Reveal second token
                self.play(FadeIn(token_2, shift=UP * 0.2), run_time=1)
                # Step 4: Repeat for effect (23s - 29s)
                self.play(
                    FadeOut(flashlight_beam),
                    robot.animate.shift(RIGHT * 1.5),
                    rate_func=linear,
                    run_time=2
                )
                # Final limiting text
                limit_text = Text("Limited Horizon: 1 Step at a time", color=RED, font_size=28)
                limit_text.next_to(robot, UP)
                self.play(Write(limit_text), run_time=2)
                self.wait(2)
        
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
