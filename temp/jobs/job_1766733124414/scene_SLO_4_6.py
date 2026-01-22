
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
                # Scene 4: Balancing the Load: The Auxiliary-Loss-Free Strategy for Expert Routing - Part 6
        # 1. SETUP
        # Split screen layout
        separator = Line(UP * 3.5, DOWN * 3.5, color=GREY, stroke_width=2)
        title_routing = Text("Routing Phase", font_size=36, color=YELLOW).move_to(UL + DOWN * 0.5 + RIGHT * 1.5)
        title_calc = Text("Calculation Phase", font_size=36, color=TEAL).move_to(UR + DOWN * 0.5 + LEFT * 1.5)
        self.play(Create(separator), Write(title_routing), Write(title_calc), run_time=1.5)
        # 2. ROUTING PHASE (LEFT SIDE)
        # Visualizing Score + Bias
        # Position: Left center
        center_left = LEFT * 3.5 + DOWN * 0.5
        # Create the blocks
        raw_score_rect = Rectangle(width=1.5, height=2.0, fill_color=BLUE, fill_opacity=0.8, color=WHITE)
        bias_rect = Rectangle(width=1.5, height=1.0, fill_color=RED, fill_opacity=0.8, color=WHITE)
        # Stack them: Bias on top of Raw
        raw_score_rect.move_to(center_left)
        bias_rect.next_to(raw_score_rect, UP, buff=0)
        # Group for animation
        routing_stack = VGroup(raw_score_rect, bias_rect)
        routing_label = MathTex(r"S_{total} = S_{raw} + \text{Bias}", font_size=32).next_to(routing_stack, UP, buff=0.5)
        # Labels for individual blocks
        lbl_raw = MathTex(r"S_{raw}", color=BLUE, font_size=24).move_to(raw_score_rect)
        lbl_bias = MathTex(r"Bias", color=RED, font_size=24).move_to(bias_rect)
        # Animate appearance
        self.play(
            GrowFromEdge(raw_score_rect, DOWN),
            FadeIn(lbl_raw),
            run_time=1.0
        )
        self.play(
            GrowFromEdge(bias_rect, DOWN),
            FadeIn(lbl_bias),
            Write(routing_label),
            run_time=1.0
        )
        # Show "Decision" (Arrow pointing to an Expert)
        expert_box = Square(side_length=1.5, color=WHITE).next_to(routing_stack, RIGHT, buff=1.0)
        expert_label = Text("Expert A", font_size=24).move_to(expert_box)
        decision_arrow = Arrow(routing_stack.get_right(), expert_box.get_left(), color=YELLOW, buff=0.1)
        self.play(
            Create(expert_box),
            Write(expert_label),
            GrowArrow(decision_arrow),
            run_time=1.5
        )
        self.wait(1)
        # 3. TRANSITION TO CALCULATION (RIGHT SIDE)
        # Move the concept to the right side
        center_right = RIGHT * 3.5 + DOWN * 0.5
        # Create copies for the right side
        calc_raw = raw_score_rect.copy()
        calc_bias = bias_rect.copy()
        calc_lbl_raw = lbl_raw.copy()
        calc_lbl_bias = lbl_bias.copy()
        calc_stack = VGroup(calc_raw, calc_bias, calc_lbl_raw, calc_lbl_bias)
        # Move them to the right
        self.play(
            TransformFromCopy(routing_stack, VGroup(calc_raw, calc_bias)),
            TransformFromCopy(VGroup(lbl_raw, lbl_bias), VGroup(calc_lbl_raw, calc_lbl_bias)),
            run_time=1.5,
            rate_func=smooth
        )
        # Position adjustments for the right side scene
        # We need an expert box on the right to receive the data
        calc_expert = expert_box.copy().move_to(center_right + RIGHT * 2)
        calc_expert_lbl = expert_label.copy().move_to(calc_expert)
        # Align the stack to the left of the expert on the right side
        target_stack_pos = center_right + LEFT * 1
        calc_stack_group = VGroup(calc_raw, calc_bias, calc_lbl_raw, calc_lbl_bias)
        self.play(
            calc_stack_group.animate.move_to(target_stack_pos),
            FadeIn(calc_expert),
            FadeIn(calc_expert_lbl),
            run_time=1.0
        )
        # 4. THE GENIUS PART: DROPPING THE BIAS
        # Narration: "Bias is ignored for actual work"
        # Create a "trash" or fade out effect for the bias
        trash_icon = MathTex(r"\times", color=RED, font_size=60).move_to(calc_bias)
        self.play(
            FadeIn(trash_icon),
            calc_bias.animate.set_opacity(0.2),
            calc_lbl_bias.animate.set_opacity(0.2),
            run_time=1.0
        )
        self.play(
            FadeOut(calc_bias),
            FadeOut(calc_lbl_bias),
            FadeOut(trash_icon),
            run_time=1.0
        )
        # 5. PROCESSING WITH RAW SCORE
        # Narration: "Uses raw, unmanipulated affinity score"
        # Move raw score into the expert
        processing_arrow = Arrow(calc_raw.get_right(), calc_expert.get_left(), color=BLUE)
        self.play(GrowArrow(processing_arrow), run_time=0.5)
        self.play(
            calc_raw.animate.move_to(calc_expert),
            calc_lbl_raw.animate.move_to(calc_expert),
            FadeOut(processing_arrow),
            run_time=1.5
        )
        # Show the clean equation
        clean_eq = MathTex(r"y = S_{raw} \cdot W_{expert}", font_size=32).next_to(calc_expert, DOWN, buff=0.5)
        self.play(Write(clean_eq), run_time=1.5)
        # 6. ACCURACY CHECKMARK
        # Narration: "Ensures calculation remains pure and accurate"
        check_group = VGroup()
        check_circle = Circle(radius=0.5, color=GREEN, fill_opacity=0.2, fill_color=GREEN).next_to(clean_eq, DOWN, buff=0.5)
        checkmark = MathTex(r"\checkmark", color=GREEN, font_size=48).move_to(check_circle)
        accuracy_text = Text("High Accuracy", font_size=24, color=GREEN).next_to(check_circle, RIGHT)
        check_group.add(check_circle, checkmark, accuracy_text)
        self.play(
            Create(check_circle),
            Write(checkmark),
            Write(accuracy_text),
            run_time=1.5,
            rate_func=smooth
        )
        self.wait(2)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 18.98
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
