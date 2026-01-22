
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
                # --- SCENE SETUP ---
        # Color Palette
        COL_INDEP = GREY_B
        COL_MTP = TEAL
        COL_TOKEN = YELLOW
        COL_ARROW = WHITE
        # Rate functions (Strict adherence: linear or smooth only)
        rf_smooth = smooth
        rf_linear = linear
        # --- PART 1: INDEPENDENT HEADS (CONTRAST) ---
        # Title
        title_indep = MathTex(r"\textbf{Independent Prediction Heads}", color=COL_INDEP).to_edge(UP)
        # Base representation (The context "The")
        context_box = Rectangle(width=3, height=1, color=BLUE, fill_opacity=0.2)
        context_label = MathTex(r"\text{Context: The''}", font_size=36).move_to(context_box)
        context_group = VGroup(context_box, context_label).shift(DOWN * 2)
        # Independent Heads (Parallel, non-touching)
        # Head 1
        arrow_1 = Arrow(start=context_box.get_top() + LEFT, end=context_box.get_top() + LEFT + UP*2, color=COL_INDEP, buff=0.1)
        pred_1_box = Square(side_length=1, color=COL_INDEP).next_to(arrow_1, UP)
        pred_1_text = MathTex(r"\text{cat}", font_size=30).move_to(pred_1_box)
        # Head 2
        arrow_2 = Arrow(start=context_box.get_top() + RIGHT, end=context_box.get_top() + RIGHT + UP*2, color=COL_INDEP, buff=0.1)
        pred_2_box = Square(side_length=1, color=COL_INDEP).next_to(arrow_2, UP)
        pred_2_text = MathTex(r"\text{sat}", font_size=30).move_to(pred_2_box)
        # "No Connection" indicator
        barrier = Line(UP, DOWN, color=RED).move_to((arrow_1.get_center() + arrow_2.get_center()) / 2).scale(1.5)
        x_mark = MathTex(r"\times", color=RED, font_size=60).move_to(barrier)
        no_link_text = MathTex(r"\text{No Dependency}", color=RED, font_size=24).next_to(x_mark, UP)
        # Animation 1: Show Independent (approx 6s)
        self.play(Write(title_indep), FadeIn(context_group), run_time=1.5, rate_func=rf_smooth)
        self.play(GrowArrow(arrow_1), Create(pred_1_box), Write(pred_1_text), run_time=1.5, rate_func=rf_smooth)
        self.play(GrowArrow(arrow_2), Create(pred_2_box), Write(pred_2_text), run_time=1.5, rate_func=rf_smooth)
        self.play(Create(barrier), FadeIn(x_mark), Write(no_link_text), run_time=1.5, rate_func=rf_smooth)
        # Clear Scene for Part 2
        indep_group = VGroup(title_indep, context_group, arrow_1, pred_1_box, pred_1_text, arrow_2, pred_2_box, pred_2_text, barrier, x_mark, no_link_text)
        self.play(FadeOut(indep_group), run_time=1.0, rate_func=rf_linear)
        # --- PART 2: DEEPSEEK MTP (CHAIN LINK) ---
        # Title
        title_mtp = MathTex(r"\textbf{DeepSeek MTP: Sequential Chain}", color=COL_MTP).to_edge(UP)
        self.play(Write(title_mtp), run_time=1.0, rate_func=rf_smooth)
        # Setup positions
        start_pos = LEFT * 4
        # 1. The Context
        token_input = MathTex(r"\text{The}", color=COL_TOKEN, font_size=48).move_to(start_pos + DOWN)
        # 2. First MTP Module (Predicts "cat")
        module_1 = Circle(radius=0.6, color=COL_MTP, fill_opacity=0.2).next_to(token_input, UP, buff=1.5).shift(RIGHT)
        arrow_in = Arrow(token_input.get_top(), module_1.get_left(), buff=0.1, color=COL_ARROW)
        label_m1 = MathTex(r"M_1", font_size=30).move_to(module_1)
        pred_cat = MathTex(r"\text{cat}", color=COL_TOKEN, font_size=40).next_to(module_1, UP, buff=0.5)
        arrow_out_1 = Arrow(module_1.get_top(), pred_cat.get_bottom(), buff=0.1, color=COL_MTP)
        # 3. Second MTP Module (Predicts "sat")
        # Positioned to the right of M1
        module_2 = Circle(radius=0.6, color=COL_MTP, fill_opacity=0.2).next_to(module_1, RIGHT, buff=2.0)
        # THE CHAIN LINK: Arrow from M1 to M2
        chain_link = Arrow(module_1.get_right(), module_2.get_left(), buff=0.1, color=GOLD, max_tip_length_to_length_ratio=0.15)
        chain_label = MathTex(r"\text{Context}", font_size=20, color=GOLD).next_to(chain_link, UP, buff=0.1)
        label_m2 = MathTex(r"M_2", font_size=30).move_to(module_2)
        pred_sat = MathTex(r"\text{sat}", color=COL_TOKEN, font_size=40).next_to(module_2, UP, buff=0.5)
        arrow_out_2 = Arrow(module_2.get_top(), pred_sat.get_bottom(), buff=0.1, color=COL_MTP)
        # Animation Sequence (approx 14s total remaining)
        # Step 1: Input "The" -> Module 1 -> "cat"
        self.play(FadeIn(token_input), run_time=1.0, rate_func=rf_smooth)
        self.play(GrowArrow(arrow_in), Create(module_1), Write(label_m1), run_time=1.5, rate_func=rf_smooth)
        self.play(GrowArrow(arrow_out_1), Write(pred_cat), run_time=1.0, rate_func=rf_smooth)
        # Step 2: The Chain Link (Crucial Moment)
        # Emphasize that M1 information flows to M2
        self.play(GrowArrow(chain_link), Write(chain_label), run_time=1.5, rate_func=rf_smooth)
        # Step 3: Module 2 -> "sat"
        self.play(Create(module_2), Write(label_m2), run_time=1.0, rate_func=rf_smooth)
        # Show that "sat" is generated
        self.play(GrowArrow(arrow_out_2), Write(pred_sat), run_time=1.0, rate_func=rf_smooth)
        # --- PART 3: HIGHLIGHT DEPENDENCY ---
        # Visual cue: "sat" depends on "cat" (via the chain)
        # Create a box around the whole chain
        dependency_rect = SurroundingRectangle(VGroup(module_1, chain_link, module_2), color=GOLD, buff=0.2)
        dependency_text = MathTex(r"\text{Coherent Structure}", color=GOLD, font_size=36).next_to(dependency_rect, DOWN)
        self.play(Create(dependency_rect), Write(dependency_text), run_time=1.5, rate_func=rf_smooth)
        # Pulse the chain link to show flow
        self.play(
            Indicate(chain_link, color=WHITE, scale_factor=1.2),
            Indicate(pred_cat, color=WHITE),
            Indicate(pred_sat, color=WHITE),
            run_time=2.0,
            rate_func=rf_linear
        )
        # Equation overlay (optional but adds technical depth)
        eq = MathTex(r"P(\text{sat} | \text{The}, \text{cat})", font_size=36, color=BLUE_B).next_to(dependency_text, DOWN)
        self.play(Write(eq), run_time=1.5, rate_func=rf_smooth)
        # Hold for final narration beat
        self.wait(2.0)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 23.732
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
