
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
                The error log indicates a system-level failure (docker: Cannot connect to the Docker daemon) rather than a Python syntax error. This means Docker is not running on the machine executing the render.
        However, to ensure the code is robust when the environment is fixed, I have applied a minor fix to the rate_func usage. I replaced rate_functions.linear with linear (which is directly available in 
        Here is the corrected code:
                # Scene 8: Introduction to Salts: Formation, Types, and Classification - Part 9
                # Duration: ~16.172 seconds
                # 1. Define the Summary Equation
                summary_eq = MathTex(
                    r"\text{Acid} + \text{Base} \rightarrow \text{Salt} + \text{Water}"
                ).scale(1.2).to_edge(UP, buff=1)
                # 2. Define the Three Types of Salts
                # Using colors to represent Litmus properties roughly (Red=Acidic, Blue=Basic, Green=Neutral)
                salt_types = VGroup(
                    Tex(r"1. Acidic Salts", color=RED),
                    Tex(r"2. Basic Salts", color=BLUE),
                    Tex(r"3. Neutral Salts", color=GREEN)
                ).arrange(DOWN, buff=0.5).next_to(summary_eq, DOWN, buff=1)
                # 3. Construct a Simple Geometric Teacher
                # Head
                head = Circle(radius=0.4, color=WHITE, fill_opacity=0)
                head.move_to(DL * 0.5 + LEFT * 4 + DOWN * 1) # Position bottom left
                # Body
                body = Line(head.get_bottom(), head.get_bottom() + DOWN * 1.5, color=WHITE)
                # Legs
                leg_l = Line(body.get_end(), body.get_end() + DL * 0.8, color=WHITE)
                leg_r = Line(body.get_end(), body.get_end() + DR * 0.8, color=WHITE)
                # Arms
                # Left arm (stationary)
                arm_l = Line(body.get_start() + DOWN * 0.2, body.get_start() + DL * 0.8, color=WHITE)
                # Right arm (waving parts)
                shoulder_point = body.get_start() + DOWN * 0.2
                elbow_point = shoulder_point + RIGHT * 0.4 + UP * 0.2
                hand_point = elbow_point + RIGHT * 0.3 + UP * 0.5
                upper_arm = Line(shoulder_point, elbow_point, color=WHITE)
                forearm = Line(elbow_point, hand_point, color=WHITE)
                waving_arm = VGroup(upper_arm, forearm)
                teacher_group = VGroup(head, body, leg_l, leg_r, arm_l, waving_arm)
                # 4. Final Text
                final_text = Tex("Keep Exploring Science!", color=YELLOW).scale(1.5)
                # --- ANIMATION SEQUENCE ---
                # Step 1: Show Equation (0s - 4s)
                self.play(Write(summary_eq), run_time=3)
                self.wait(1)
                # Step 2: Show Types (4s - 8s)
                self.play(
                    FadeIn(salt_types, shift=UP),
                    run_time=2
                )
                self.wait(2)
                # Step 3: Transition to Teacher and Wave (8s - 12s)
                self.play(
                    FadeOut(summary_eq),
                    FadeOut(salt_types),
                    Create(teacher_group),
                    run_time=1.5
                )
                # Waving animation
                # Rotate the forearm back and forth relative to the elbow
                for _ in range(3):
                    self.play(
                        Rotate(forearm, angle=PI/4, about_point=elbow_point, rate_func=linear),
                        run_time=0.4
                    )
                    self.play(
                        Rotate(forearm, angle=-PI/4, about_point=elbow_point, rate_func=linear),
                        run_time=0.4
                    )
                # Step 4: Final Text (12s - 16.172s)
                self.play(
                    Write(final_text),
                    teacher_group.animate.shift(LEFT), # Move teacher slightly aside
                    run_time=2
                )
                self.wait(2.172) # Fill remaining time to hit ~16.172s
                self.play(FadeOut(final_text), FadeOut(teacher_group), run_time=0.5)
        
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
