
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
                # Scene 4: A New Way to Learn: Multi-Token Prediction (MTP) - Part 5
        # Create the dividing line and titles
        divider = Line(UP * 3.5, DOWN * 3.5, color=GREY, stroke_width=2)
        title_std = Text("Standard Training", font_size=32, color=BLUE_B).move_to(UL + DOWN * 0.5 + RIGHT * 1.5)
        title_mtp = Text("MTP Training", font_size=32, color=TEAL_B).move_to(UR + DOWN * 0.5 + LEFT * 1.5)
        # ----------------- VISUAL SETUP -----------------
        # Neural Network Boxes (Abstract representations)
        # Left: Standard Model
        std_model = VGroup(
            RoundedRectangle(height=4, width=2, corner_radius=0.2, color=BLUE, fill_opacity=0.2),
            Text("Model", font_size=20).move_to(LEFT * 3.5)
        ).move_to(LEFT * 3.5)
        # Right: MTP Model (Same size, different internal structure implied by outputs)
        mtp_model = VGroup(
            RoundedRectangle(height=4, width=2, corner_radius=0.2, color=TEAL, fill_opacity=0.2),
            Text("Model", font_size=20).move_to(RIGHT * 3.5)
        ).move_to(RIGHT * 3.5)
        # Setup Scene
        self.play(
            Create(divider),
            Write(title_std),
            Write(title_mtp),
            FadeIn(std_model),
            FadeIn(mtp_model),
            run_time=1.5
        )
        # ----------------- ANIMATION LOOPS -----------------
        # Define input tokens (small squares)
        input_token_std = Square(side_length=0.4, color=WHITE, fill_opacity=1).next_to(std_model, DOWN, buff=0.5)
        input_token_mtp = Square(side_length=0.4, color=WHITE, fill_opacity=1).next_to(mtp_model, DOWN, buff=0.5)
        # Define Output locations
        # Standard: One output at the UP
        std_out_point = std_model.get_top() + UP * 0.5
        std_check = MathTex(r"\checkmark", color=GREEN).scale(1.5).move_to(std_out_point + UP * 0.5)
        # MTP: Multiple outputs at different "depths" (heights along the model)
        mtp_out_points = [
            mtp_model.get_right() + UP * 1.0 + LEFT * 0.1,
            mtp_model.get_right() + UP * 0.3 + LEFT * 0.1,
            mtp_model.get_right() + DOWN * 0.4 + LEFT * 0.1,
            mtp_model.get_right() + DOWN * 1.1 + LEFT * 0.1,
        ]
        mtp_checks = VGroup(*[
            MathTex(r"\checkmark", color=GREEN).scale(1.2).next_to(p, RIGHT, buff=0.2)
            for p in mtp_out_points
        ])
        # Create Efficiency Bars (DOWN of screen)
        bar_label = Text("Learning Efficiency", font_size=24).to_edge(DOWN, buff=1.0)
        bar_bg_std = Rectangle(width=3, height=0.3, color=GREY).next_to(bar_label, UP, buff=0.2).shift(LEFT * 3.5)
        bar_bg_mtp = Rectangle(width=3, height=0.3, color=GREY).next_to(bar_label, UP, buff=0.2).shift(RIGHT * 3.5)
        bar_fill_std = Rectangle(width=0.01, height=0.3, color=BLUE, fill_opacity=1).align_to(bar_bg_std, LEFT)
        bar_fill_mtp = Rectangle(width=0.01, height=0.3, color=TEAL, fill_opacity=1).align_to(bar_bg_mtp, LEFT)
        self.play(
            Write(bar_label),
            Create(bar_bg_std),
            Create(bar_bg_mtp),
            FadeIn(bar_fill_std),
            FadeIn(bar_fill_mtp),
            run_time=1.0
        )
        # ----------------- THE "TRAINING" LOOP -----------------
        # We will simulate 3 rapid passes to show the accumulation of efficiency
        for i in range(3):
            # 1. Inputs enter
            # Reset positions
            inp_s = input_token_std.copy().move_to(std_model.get_bottom() + DOWN*0.5)
            inp_m = input_token_mtp.copy().move_to(mtp_model.get_bottom() + DOWN*0.5)
            self.play(
                inp_s.animate.move_to(std_model.get_center()),
                inp_m.animate.move_to(mtp_model.get_center()),
                run_time=0.8,
                rate_func=linear
            )
            # 2. Processing flash
            self.play(
                std_model[0].animate.set_fill(BLUE, opacity=0.5),
                mtp_model[0].animate.set_fill(TEAL, opacity=0.5),
                run_time=0.3
            )
            self.play(
                std_model[0].animate.set_fill(BLUE, opacity=0.2),
                mtp_model[0].animate.set_fill(TEAL, opacity=0.2),
                run_time=0.3
            )
            # 3. Outputs and Checks appear
            # Standard: One check
            # MTP: Four checks simultaneously
            # Calculate bar growth
            # Standard grows a tiny bit
            new_width_std = 0.5 + (i * 0.8) 
            # MTP grows HUGE
            new_width_mtp = 1.0 + (i * 2.5)
            if new_width_mtp > 2.9: new_width_mtp = 2.9
            self.play(
                FadeIn(std_check, shift=UP*0.5),
                LaggedStart(*[FadeIn(c, shift=RIGHT*0.5) for c in mtp_checks], lag_ratio=0.1),
                # Update Bars
                bar_fill_std.animate.become(
                    Rectangle(width=new_width_std/3, height=0.3, color=BLUE, fill_opacity=1).align_to(bar_bg_std, LEFT)
                ),
                bar_fill_mtp.animate.become(
                    Rectangle(width=new_width_mtp, height=0.3, color=TEAL, fill_opacity=1).align_to(bar_bg_mtp, LEFT)
                ),
                run_time=1.0
            )
            # 4. Fade out checks and inputs to reset for next loop
            self.play(
                FadeOut(std_check),
                FadeOut(mtp_checks),
                FadeOut(inp_s),
                FadeOut(inp_m),
                run_time=0.5
            )
        # ----------------- FINAL EMPHASIS -----------------
        # Highlight the full bar on MTP side
        glow_rect = bar_bg_mtp.copy().set_color(YELLOW).set_stroke(width=4)
        efficiency_text = Text("High Data Efficiency!", font_size=24, color=YELLOW).next_to(bar_bg_mtp, UP)
        # Add multiple checks permanently on MTP side to show density
        final_checks = mtp_checks.copy()
        self.play(
            Create(glow_rect),
            Write(efficiency_text),
            FadeIn(final_checks),
            run_time=1.5
        )
        # Hold for narration
        self.wait(3)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 18.428
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
