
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
                # Scene 4: A New Way to Learn: Multi-Token Prediction (MTP) - Part 4
        # Duration: ~20.5 seconds
        # 1. SETUP OBJECTS
        # Main Model (Shared Trunk) - The foundation
        main_model_box = RoundedRectangle(
            corner_radius=0.2, 
            width=6, 
            height=1.5, 
            fill_color=BLUE_E, 
            fill_opacity=0.8, 
            stroke_color=BLUE
        ).to_edge(DOWN, buff=1.0)
        main_label = Text("Main Model / Shared Trunk", font_size=24, color=WHITE).move_to(main_model_box)
        main_group = VGroup(main_model_box, main_label)
        # MTP Module 1 (Helper Brain 1) - Predicts t+1
        mtp1_box = RoundedRectangle(
            corner_radius=0.15, 
            width=2.5, 
            height=1.2, 
            fill_color=TEAL_E, 
            fill_opacity=0.8, 
            stroke_color=TEAL
        ).next_to(main_model_box, UP, buff=1.5).shift(LEFT * 2)
        mtp1_label = Text("MTP Module 1", font_size=20, color=WHITE).move_to(mtp1_box)
        mtp1_group = VGroup(mtp1_box, mtp1_label)
        # MTP Module 2 (Helper Brain 2) - Predicts t+2
        mtp2_box = RoundedRectangle(
            corner_radius=0.15, 
            width=2.5, 
            height=1.2, 
            fill_color=GREEN_E, 
            fill_opacity=0.8, 
            stroke_color=GREEN
        ).next_to(mtp1_box, RIGHT, buff=1.5)
        mtp2_label = Text("MTP Module 2", font_size=20, color=WHITE).move_to(mtp2_box)
        mtp2_group = VGroup(mtp2_box, mtp2_label)
        # Connections (The "Causal Chain")
        # Line from Main to MTP1
        line_main_to_1 = Arrow(
            start=main_model_box.get_top() + LEFT*1.5, 
            end=mtp1_box.get_bottom(), 
            buff=0.1, 
            color=BLUE_A,
            max_tip_length_to_length_ratio=0.1
        )
        # Line from MTP1 to MTP2 (The sequential connection)
        line_1_to_2 = Arrow(
            start=mtp1_box.get_right(), 
            end=mtp2_box.get_left(), 
            buff=0.1, 
            color=TEAL_A,
            max_tip_length_to_length_ratio=0.15
        )
        # Also connect Main to MTP2 (Shared context)
        line_main_to_2 = Arrow(
            start=main_model_box.get_top() + RIGHT*1.5, 
            end=mtp2_box.get_bottom(), 
            buff=0.1, 
            color=BLUE_A,
            max_tip_length_to_length_ratio=0.1
        )
        # Predictions (Outputs)
        # Output for MTP1
        pred1_arrow = Arrow(start=mtp1_box.get_top(), end=mtp1_box.get_top() + UP*0.8, buff=0, color=TEAL)
        pred1_tex = MathTex(r"\hat{y}_{t+1}", color=TEAL).next_to(pred1_arrow, UP, buff=0.1)
        pred1_group = VGroup(pred1_arrow, pred1_tex)
        # Output for MTP2
        pred2_arrow = Arrow(start=mtp2_box.get_top(), end=mtp2_box.get_top() + UP*0.8, buff=0, color=GREEN)
        pred2_tex = MathTex(r"\hat{y}_{t+2}", color=GREEN).next_to(pred2_arrow, UP, buff=0.1)
        pred2_group = VGroup(pred2_arrow, pred2_tex)
        # 2. ANIMATION SEQUENCE
        # Step 1: Introduce Main Model
        self.play(
            FadeIn(main_group, shift=UP),
            run_time=2,
            rate_func=smooth
        )
        self.wait(1)
        # Step 2: Introduce "Helper Brains" (MTP Modules)
        # "Technically, they achieve this by adding extra sequential modules..."
        self.play(
            Create(mtp1_box),
            Write(mtp1_label),
            Create(line_main_to_1),
            run_time=2,
            rate_func=smooth
        )
        # "...Module 1 predicts the second token..."
        self.play(
            GrowArrow(pred1_arrow),
            Write(pred1_tex),
            mtp1_box.animate.set_stroke(width=6), # Highlight
            run_time=2
        )
        self.play(mtp1_box.animate.set_stroke(width=4), run_time=0.5)
        # Step 3: Introduce Module 2 and the Chain
        # "...Module 2 predicts the third, and so on."
        self.play(
            Create(mtp2_box),
            Write(mtp2_label),
            Create(line_main_to_2),
            run_time=2,
            rate_func=smooth
        )
        # Show connection between modules ("connected to the previous one")
        self.play(
            Create(line_1_to_2),
            run_time=1.5
        )
        self.play(
            GrowArrow(pred2_arrow),
            Write(pred2_tex),
            mtp2_box.animate.set_stroke(width=6), # Highlight
            run_time=2
        )
        self.play(mtp2_box.animate.set_stroke(width=4), run_time=0.5)
        # Step 4: Visualize Data Flow (Glowing Lines)
        # "They keep the complete causal chain..."
        # Create a glowing dot effect moving through the system
        flow_dot_1 = Dot(color=YELLOW).move_to(main_model_box.get_bottom())
        flow_path_1 = PathVMobject()
        flow_path_1.set_points_as_corners([
            main_model_box.get_bottom(), 
            main_model_box.get_center(), 
            main_model_box.get_top() + LEFT*1.5,
            mtp1_box.get_bottom(),
            mtp1_box.get_center(),
            mtp1_box.get_top()
        ])
        flow_dot_2 = Dot(color=YELLOW).move_to(mtp1_box.get_right())
        flow_path_2 = PathVMobject()
        flow_path_2.set_points_as_corners([
            mtp1_box.get_right(),
            mtp2_box.get_left(),
            mtp2_box.get_center(),
            mtp2_box.get_top()
        ])
        self.play(
            MoveAlongPath(flow_dot_1, flow_path_1),
            run_time=2,
            rate_func=linear
        )
        self.play(
            FadeOut(flow_dot_1),
            MoveAlongPath(flow_dot_2, flow_path_2),
            Flash(pred1_tex, color=TEAL, flash_radius=0.5),
            Flash(pred2_tex, color=GREEN, flash_radius=0.5),
            run_time=2,
            rate_func=linear
        )
        self.wait(3)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 20.468
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
