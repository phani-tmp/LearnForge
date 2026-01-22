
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
                # ---------------------------------------------------------
        # SETUP & LAYOUT
        # ---------------------------------------------------------
        # Split screen divider
        divider = Line(UP * 4, DOWN * 4, stroke_width=2, color=GREY)
        # Titles
        title_left = Text("Routing Decision", font_size=36, color=BLUE).to_corner(UL).shift(RIGHT*1)
        title_right = Text("Expert Computation", font_size=36, color=YELLOW).to_corner(UR).shift(LEFT*1)
        # ---------------------------------------------------------
        # OBJECTS: LEFT SIDE (The Doorman/Routing)
        # ---------------------------------------------------------
        # The Token (Data)
        token = VGroup(
            Circle(radius=0.4, color=TEAL, fill_opacity=0.5),
            MathTex(r"x", color=WHITE, font_size=36)
        ).move_to(LEFT * 4)
        # The Gate (Doorman)
        gate_top = Rectangle(width=0.5, height=2, color=BLUE_E, fill_opacity=1).move_to(LEFT * 1.5 + UP * 1.5)
        gate_bottom = Rectangle(width=0.5, height=2, color=BLUE_E, fill_opacity=1).move_to(LEFT * 1.5 + DOWN * 1.5)
        gate = VGroup(gate_top, gate_bottom)
        # The Biased Score Equation
        # s_route = x.e + bias
        lbl_route = MathTex(r"Score_{route}", font_size=32, color=BLUE).next_to(token, UP, buff=0.5)
        eq_route = MathTex(
            r"=", r"x \cdot e", r"+", r"Bias", 
            font_size=36
        ).next_to(lbl_route, RIGHT)
        # Color the bias red to emphasize it
        eq_route[3].set_color(RED)
        # Group for left equation
        eq_group_left = VGroup(lbl_route, eq_route)
        # ---------------------------------------------------------
        # OBJECTS: RIGHT SIDE (The Expert/Worker)
        # ---------------------------------------------------------
        # The Expert Unit
        expert_box = Square(side_length=2, color=YELLOW, fill_opacity=0.2).move_to(RIGHT * 4)
        expert_label = Text("Expert", font_size=24, color=YELLOW).next_to(expert_box, UP)
        expert_inner = MathTex(r"f(x)", color=YELLOW).move_to(expert_box.get_center())
        expert_group = VGroup(expert_box, expert_label, expert_inner)
        # The Pure Score Equation (Target)
        # s_final = x.e
        lbl_final = MathTex(r"Score_{final}", font_size=32, color=YELLOW).move_to(RIGHT * 2 + UP * 2.5)
        eq_final = MathTex(r"=", r"x \cdot e", font_size=36).next_to(lbl_final, RIGHT)
        # ---------------------------------------------------------
        # ANIMATION SEQUENCE
        # ---------------------------------------------------------
        # 1. Intro Split Screen (2s)
        self.play(
            Create(divider),
            Write(title_left),
            Write(title_right),
            run_time=1.5
        )
        # 2. Show Token and Routing Logic (4s)
        self.play(
            FadeIn(token, shift=RIGHT),
            FadeIn(gate),
            run_time=1
        )
        self.play(Write(eq_group_left), run_time=1.5)
        self.wait(0.5)
        # Highlight the Bias used for routing
        self.play(
            Indicate(eq_route[3], color=RED, scale_factor=1.5),
            run_time=1
        )
        # 3. Gate Opens based on Bias (2s)
        self.play(
            gate_top.animate.shift(UP * 0.8),
            gate_bottom.animate.shift(DOWN * 0.8),
            rate_func=smooth,
            run_time=1
        )
        self.wait(1)
        # 4. Token moves and Bias Drops (6s)
        # Narrative: "Once inside, bias is ignored."
        # Animate Token crossing the line
        target_token_pos = expert_box.get_center()
        # We will transform the equation while moving
        # Create a copy of the 'x.e' part to move to the right
        pure_term = eq_route[1].copy() # x \cdot e
        bias_term = eq_route[3].copy() # Bias
        plus_sign = eq_route[2].copy() # +
        self.play(
            token.animate.move_to(target_token_pos),
            # Fade out left specific labels
            FadeOut(lbl_route),
            FadeOut(eq_route[0]), # =
            # Move the terms
            pure_term.animate.move_to(eq_final[1].get_center()),
            bias_term.animate.move_to(divider.get_center() + UP*1),
            plus_sign.animate.move_to(divider.get_center() + UP*1 + LEFT*0.3),
            run_time=3,
            rate_func=linear
        )
        # The "Dropping" of the bias
        # Bias hits the "firewall/divider" and falls down
        self.play(
            FadeOut(plus_sign),
            bias_term.animate.shift(DOWN * 3).set_opacity(0),
            FadeIn(lbl_final),
            FadeIn(eq_final[0]), # =
            FadeIn(expert_group),
            run_time=2
        )
        # 5. Computation happens (4s)
        # Flash the expert box indicating work
        self.play(
            expert_box.animate.set_fill(YELLOW, opacity=0.5),
            Indicate(pure_term, color=YELLOW), # Emphasize pure score
            run_time=1
        )
        self.play(
            expert_box.animate.set_fill(YELLOW, opacity=0.2),
            run_time=1
        )
        # 6. Conclusion Text (4s)
        conclusion_text = Text("Decoupling Routing from Computation", font_size=32, color=WHITE)
        conclusion_text.to_edge(DOWN, buff=1)
        bg_rect = SurroundingRectangleangle(conclusion_text, color=BLACK, fill_opacity=0.8)
        self.play(
            Create(bg_rect),
            Write(conclusion_text),
            run_time=2
        )
        self.wait(2)
        # Cleanup for visual clarity if needed (optional, just waiting out the scene)
        self.wait(2)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 24.38
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
