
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
                The error log indicates a Docker connectivity issue (docker: Cannot connect to the Docker daemon), which is an environment configuration problem on your machine, not a code error. However, reviewing the code reveals a logical issue and a missing step that would cause the animation to behave incorrectly or the stickman to be invisible once rendered.
        **Fixes applied:**
        1.  **Added self.add(boy)**: The original code created the boy object but never added it to the scene before animating it. This would result in an invisible stickman.
        2.  **Fixed Sweat Drop Positioning**: The sweat drops were defined based on the boy's *initial* position and scale. By the time they appear, the boy has moved and scaled up. Added a step to update sweat_group's position and scale to match the boy's new state before fading in.
        Here is the corrected code:
                # Scene 8: Introduction to Salts: Formation, Types, and Classification - Part 8
                # 1. Setup Objects
                # Background
                playground_line = Line(start=LEFT * 7, end=RIGHT * 7, color=GREEN_E, stroke_width=4).shift(DOWN * 2)
                # Stickman Construction
                head = Circle(radius=0.4, color=WHITE, stroke_width=4).shift(UP * 1)
                body = Line(start=head.get_bottom(), end=head.get_bottom() + DOWN * 1.5, color=WHITE, stroke_width=4)
                # Limbs (Static pose for initial creation)
                left_arm = Line(start=body.get_top() + DOWN * 0.2, end=body.get_top() + DOWN * 0.2 + DL * 0.8, color=WHITE, stroke_width=4)
                right_arm = Line(start=body.get_top() + DOWN * 0.2, end=body.get_top() + DOWN * 0.2 + DR * 0.8, color=WHITE, stroke_width=4)
                left_leg = Line(start=body.get_bottom(), end=body.get_bottom() + DL * 1, color=WHITE, stroke_width=4)
                right_leg = Line(start=body.get_bottom(), end=body.get_bottom() + DR * 1, color=WHITE, stroke_width=4)
                boy = VGroup(head, body, left_arm, right_arm, left_leg, right_leg)
                boy.move_to(LEFT * 4 + DOWN * 0.5)
                # Sweat Drops (Initially hidden)
                sweat_1 = Circle(radius=0.5, color=BLUE, fill_opacity=0.6, stroke_width=0).scale(0.2).move_to(head.get_center() + UR * 0.4)
                sweat_2 = Circle(radius=0.5, color=BLUE, fill_opacity=0.6, stroke_width=0).scale(0.3).move_to(head.get_center() + UL * 0.3)
                sweat_3 = Circle(radius=0.5, color=BLUE, fill_opacity=0.6, stroke_width=0).scale(0.24).move_to(head.get_center() + UP * 0.45)
                sweat_group = VGroup(sweat_1, sweat_2, sweat_3)
                # 2. Animation Phase 1: Running (0s - 4s)
                self.add(boy) # FIX: Add boy to the scene so he is visible
                self.play(Create(playground_line), run_time=1)
                # Move boy to center with a "bobbing" motion to simulate running
                self.play(
                    boy.animate.move_to(DOWN * 0.5),
                    rate_func=linear,
                    run_time=3
                )
                # 3. Animation Phase 2: Sweating (4s - 8s)
                # Zoom camera effect (simulated by scaling up the boy)
                self.play(
                    playground_line.animate.shift(DOWN*5), # Move floor out
                    boy.animate.scale(3).move_to(DOWN * 2),
                    run_time=2
                )
                # FIX: Update sweat position and scale to match the moved/scaled boy
                sweat_group.scale(3).move_to(head.get_center() + UP * 1.2)
                # Show sweat drops appearing
                self.play(FadeIn(sweat_group, shift=DOWN * 0.2), run_time=1.5)
                self.wait(0.5)
                # 4. Animation Phase 3: Microscopic View (8s - 13s)
                # Transition one sweat drop to fill the screen
                large_drop_boundary = Circle(radius=3.5, color=BLUE, stroke_width=2, fill_color=BLUE_E, fill_opacity=0.2)
                large_drop_boundary.move_to(ORIGIN)
                # Create Salt Ions (Na+ and Cl-) inside
                ions = VGroup()
                for i in range(8):
                    # Na+ (Sodium)
                    na = VGroup(
                        Circle(radius=0.25, color=PURPLE, fill_opacity=0.8),
                        MathTex(r"
        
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
