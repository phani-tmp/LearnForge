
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
                # Scene 4: Predicting the Future - Multi-Token Prediction - Part 3
        # 1. SETUP & DEFINITIONS
        # Define the main blocks representing the architecture layers
        # Using a vertical stack to represent the "building on UP" architecture
        main_model_box = Rectangle(height=1.5, width=5, color=BLUE, fill_opacity=0.2).to_edge(DOWN, buff=1.0)
        main_label = MathTex(r"\text{Main Model (Transformer)}", font_size=36).move_to(main_model_box)
        main_group = VGroup(main_model_box, main_label)
        mtp1_box = Rectangle(height=1.2, width=3.5, color=TEAL, fill_opacity=0.2).next_to(main_model_box, UP, buff=1.5)
        mtp1_label = MathTex(r"\text{MTP Module 1}", font_size=32).move_to(mtp1_box)
        mtp1_group = VGroup(mtp1_box, mtp1_label)
        mtp2_box = Rectangle(height=1.2, width=3.5, color=GREEN, fill_opacity=0.2).next_to(mtp1_box, UP, buff=1.5)
        mtp2_label = MathTex(r"\text{MTP Module 2}", font_size=32).move_to(mtp2_box)
        mtp2_group = VGroup(mtp2_box, mtp2_label)
        # Define the predictions (tokens) appearing to the right
        token_main = MathTex(r"\text{Token } t_{k+1}", color=BLUE).next_to(main_model_box, RIGHT, buff=1)
        token_mtp1 = MathTex(r"\text{Token } t_{k+2}", color=TEAL).next_to(mtp1_box, RIGHT, buff=1)
        token_mtp2 = MathTex(r"\text{Token } t_{k+3}", color=GREEN).next_to(mtp2_box, RIGHT, buff=1)
        # Define connections (The Causal Chain)
        # Arrow from Main to MTP1
        arrow_1 = Arrow(start=main_model_box.get_top(), end=mtp1_box.get_bottom(), color=GREY_B, buff=0.1)
        # Arrow from MTP1 to MTP2
        arrow_2 = Arrow(start=mtp1_box.get_top(), end=mtp2_box.get_bottom(), color=GREY_B, buff=0.1)
        # Arrows pointing to tokens
        arrow_out_main = Arrow(start=main_model_box.get_right(), end=token_main.get_left(), color=BLUE, buff=0.2)
        arrow_out_mtp1 = Arrow(start=mtp1_box.get_right(), end=token_mtp1.get_left(), color=TEAL, buff=0.2)
        arrow_out_mtp2 = Arrow(start=mtp2_box.get_right(), end=token_mtp2.get_left(), color=GREEN, buff=0.2)
        # Causal Chain Label
        chain_label = MathTex(r"\text{The Causal Chain}", color=YELLOW, font_size=40)
        chain_label.rotate(90 * DEGREES).next_to(VGroup(mtp1_box, mtp2_box), LEFT, buff=1)
        chain_brace = Brace(VGroup(main_model_box, mtp2_box), LEFT, buff=0.2)
        # 2. ANIMATION SEQUENCE
        # Phase 1: Main Model & Foundation (0s - 5s)
        self.play(
            Create(main_model_box),
            Write(main_label),
            run_time=2,
            rate_func=smooth
        )
        self.wait(0.5)
        # Show main prediction
        self.play(
            GrowArrow(arrow_out_main),
            FadeIn(token_main, shift=LEFT),
            run_time=1.5
        )
        # Phase 2: MTP Module 1 (5s - 10s)
        self.play(
            GrowArrow(arrow_1),
            FadeIn(mtp1_group, shift=UP),
            run_time=2
        )
        self.play(
            GrowArrow(arrow_out_mtp1),
            Write(token_mtp1),
            run_time=1.5
        )
        # Phase 3: MTP Module 2 & Causal Logic (10s - 16s)
        self.play(
            GrowArrow(arrow_2),
            FadeIn(mtp2_group, shift=UP),
            run_time=2
        )
        self.play(
            GrowArrow(arrow_out_mtp2),
            Write(token_mtp2),
            run_time=1.5
        )
        # Phase 4: Highlighting the Chain (16s - 22.82s)
        # Show the dependency flow
        flow_dot = Dot(color=YELLOW).move_to(main_model_box.get_center())
        path = VMobject()
        path.set_points_smoothly([
            main_model_box.get_center(),
            mtp1_box.get_center(),
            mtp2_box.get_center()
        ])
        self.play(
            Create(chain_brace),
            Write(chain_label),
            MoveAlongPath(flow_dot, path, run_time=2.5, rate_func=linear),
        )
        # Pulse the arrows to emphasize the upward flow of information
        self.play(
            arrow_1.animate.set_color(YELLOW),
            arrow_2.animate.set_color(YELLOW),
            Indicate(token_mtp1, color=YELLOW),
            Indicate(token_mtp2, color=YELLOW),
            run_time=2
        )
        # Final hold to let the viewer absorb the structure
        self.wait(2)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 22.82
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
