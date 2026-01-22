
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
                # Scene 4: Future Planning: The Multi-Token Prediction (MTP) Training Objective - Part 4
        # Duration: ~27.668 seconds
        # 1. Setup Visual Layout (Simulated Zoom on Inter-Module Connection)
        # We focus on the space between Module K-1 (Bottom) and Module K (Top)
        # --- Objects ---
        # Module 1 (Previous Depth) - Only showing top part
        mod1_rect = Rectangle(width=5, height=2, color=GREY, fill_opacity=0.2).to_edge(DOWN, buff=-0.5)
        mod1_label = Text("Module k-1", font_size=24, color=GREY_B).move_to(mod1_rect.get_center() + UP*0.5)
        mod1_group = VGroup(mod1_rect, mod1_label)
        # Module 2 (Current Depth) - Only showing bottom part
        mod2_rect = Rectangle(width=5, height=2, color=WHITE, fill_opacity=0.1).to_edge(UP, buff=-0.5)
        mod2_label = Text("Module k (Transformer Block)", font_size=24, color=WHITE).move_to(mod2_rect.get_center() + DOWN*0.5)
        mod2_group = VGroup(mod2_rect, mod2_label)
        # Connection Path
        path_line = Line(start=mod1_rect.get_top(), end=mod2_rect.get_bottom(), color=GREY_C, stroke_width=2)
        arrow_tip = Arrow(start=path_line.get_end() + DOWN*0.1, end=path_line.get_end(), color=GREY_C, buff=0).get_tip()
        # RMSNorm Block (The "Gate" before mixing)
        rms_box = RoundedRectangle(corner_radius=0.1, width=1.8, height=0.6, color=TEAL, fill_opacity=0.3)
        rms_box.move_to(path_line.get_center() + DOWN*0.5)
        rms_label = Text("RMSNorm", font_size=16, color=TEAL_A).move_to(rms_box.get_center())
        rms_group = VGroup(rms_box, rms_label)
        # Data Packets
        # 1. Hidden State (from previous module)
        hidden_state = RoundedRectangle(corner_radius=0.1, width=0.4, height=0.6, color=BLUE, fill_opacity=0.8)
        hidden_label = MathTex(r"h_{k-1}", font_size=20, color=WHITE).move_to(hidden_state.get_center())
        hidden_packet = VGroup(hidden_state, hidden_label).move_to(mod1_rect.get_top() + DOWN*0.5)
        # 2. Truth Token Embedding
        truth_state = RoundedRectangle(corner_radius=0.1, width=0.4, height=0.6, color=GOLD, fill_opacity=0.8)
        truth_label = MathTex(r"t_{i+k}", font_size=20, color=BLACK).move_to(truth_state.get_center())
        truth_packet = VGroup(truth_state, truth_label).move_to(rms_box.get_center() + RIGHT*3) # Start off-screen right
        # 3. Combined State
        combined_state = RoundedRectangle(corner_radius=0.1, width=0.4, height=0.6, color=GREEN, fill_opacity=0.8)
        combined_label = MathTex(r"h_k", font_size=20, color=WHITE).move_to(combined_state.get_center())
        combined_packet = VGroup(combined_state, combined_label) # Position determined later
        # Equation
        equation = MathTex(
            r"h_k",                              # 0
            r"=",                                # 1
            r"\text{RMSNorm}(h_{k-1})",          # 2
            r"+",                                # 3
            r"\text{Emb}(t_{i+k})"               # 4
        ).scale(0.9).to_edge(LEFT, buff=1)
        # Color coding equation
        equation[0].set_color(GREEN)
        equation[2].set_color(BLUE)
        equation[4].set_color(GOLD)
        # --- Animations ---
        # 0s - 3s: Intro layout
        self.play(
            FadeIn(mod1_group, shift=UP),
            FadeIn(mod2_group, shift=DOWN),
            Create(path_line),
            run_time=2,
            rate_func=smooth
        )
        self.wait(1)
        # 3s - 8s: Hidden State moves up and passes through RMSNorm
        self.play(FadeIn(hidden_packet, shift=UP), run_time=1)
        self.play(
            Create(rms_group),
            hidden_packet.animate.move_to(rms_box.get_center()),
            run_time=2,
            rate_func=linear
        )
        self.wait(0.5)
        # Move hidden packet slightly up to prepare for mixing
        mix_point = path_line.get_center() + UP*0.8
        self.play(hidden_packet.animate.move_to(mix_point + LEFT*0.5), run_time=1.5, rate_func=smooth)
        # 8s - 14s: Truth Token enters and Merges
        # Narration: "combine it with the embedding of the actual truth token..."
        self.play(
            FadeIn(truth_packet, shift=LEFT),
            truth_packet.animate.move_to(mix_point + RIGHT*0.5),
            run_time=2,
            rate_func=smooth
        )
        self.wait(0.5)
        # Visualizing the Addition/Mixing
        plus_sign = MathTex("+", font_size=40).move_to(mix_point)
        self.play(FadeIn(plus_sign), run_time=0.5)
        self.wait(1)
        # Merge animation
        self.play(
            ReplacementTransform(hidden_packet, combined_packet.move_to(mix_point)),
            ReplacementTransform(truth_packet, combined_packet),
            FadeOut(plus_sign),
            run_time=1.5,
            rate_func=smooth
        )
        # Flash to indicate new state
        self.play(Flash(combined_packet, color=GREEN, line_length=0.2), run_time=0.5)
        # 14s - 19s: Enter next module
        # Narration: "...figure out the next piece in the sequence."
        self.play(
            combined_packet.animate.move_to(mod2_rect.get_bottom() + UP*1),
            FadeOut(rms_group),
            run_time=3,
            rate_func=linear
        )
        self.wait(2)
        # 19s - 27.668s: Equation Highlight
        # Narration: Explaining the formula
        self.play(Write(equation), run_time=2.5)
        # Highlight parts of equation corresponding to the visual history
        rect_h_prev = SurroundingRectangle(equation[2], color=BLUE, buff=0.1)
        rect_t_curr = SurroundingRectangle(equation[4], color=GOLD, buff=0.1)
        rect_h_next = SurroundingRectangle(equation[0], color=GREEN, buff=0.1)
        self.play(Create(rect_h_prev), run_time=1)
        self.play(ReplacementTransform(rect_h_prev, rect_t_curr), run_time=1)
        self.play(ReplacementTransform(rect_t_curr, rect_h_next), run_time=1)
        self.play(FadeOut(rect_h_next), run_time=1)
        self.wait(2.168) # Pad to exact time
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 27.668
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
