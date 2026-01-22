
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
                # Scene 3: Balancing the Workload - Auxiliary-Loss-Free Strategy - Part 3
        # 1. SETUP OBJECTS
        # Router Hub
        router = Circle(radius=0.8, color=TEAL).set_fill(TEAL, opacity=0.2)
        router_label = Text("Router", font_size=20).move_to(router)
        router_group = VGroup(router, router_label).move_to(DOWN * 1.5)
        # Experts (3 Experts: Left, ORIGIN, Right)
        # ORIGIN is the "Idle" one we want to target
        expert_box_config = {"height": 1.2, "width": 1.2, "color": BLUE}
        expert_1 = Square(**expert_box_config).move_to(UP * 2 + LEFT * 3)
        expert_2 = Square(**expert_box_config).move_to(UP * 2) # The Idle Expert
        expert_3 = Square(**expert_box_config).move_to(UP * 2 + RIGHT * 3)
        # Expert Labels
        lbl_1 = Text("Busy", font_size=16, color=RED).next_to(expert_1, UP)
        lbl_2 = Text("Idle", font_size=16, color=GREEN).next_to(expert_2, UP)
        lbl_3 = Text("Busy", font_size=16, color=RED).next_to(expert_3, UP)
        experts = VGroup(expert_1, expert_2, expert_3)
        labels = VGroup(lbl_1, lbl_2, lbl_3)
        # Token
        token = Dot(radius=0.15, color=YELLOW)
        token.move_to(DOWN * 3.5)
        # 2. ANIMATION START
        # Intro: Show structure
        self.play(
            Create(router_group),
            Create(experts),
            run_time=2,
            rate_func=smooth
        )
        self.play(Write(labels), run_time=1)
        # Token enters Router
        self.play(
            token.animate.move_to(router.get_center()),
            run_time=1.5,
            rate_func=smooth
        )
        # 3. AFFINITY SCORES
        # Floating numbers representing raw affinity
        # Scenario: Expert 1 is naturally the best match (2.1), Expert 2 is low (0.9)
        score_1 = MathTex(r"2.1", color=WHITE).next_to(expert_1, DOWN)
        score_2 = MathTex(r"0.9", color=WHITE).next_to(expert_2, DOWN)
        score_3 = MathTex(r"1.8", color=WHITE).next_to(expert_3, DOWN)
        score_group = VGroup(score_1, score_2, score_3)
        self.play(
            FadeIn(score_group, shift=UP),
            run_time=1.5
        )
        # 4. THE BIAS MECHANISM (The "Manager" Logic)
        # Highlight the idle expert
        self.play(
            expert_2.animate.set_stroke(GREEN, width=6),
            lbl_2.animate.scale(1.2),
            run_time=1
        )
        # Create the Bias Term
        bias_text = MathTex(r"+ \text{Bias}", color=YELLOW).scale(0.8)
        bias_text.move_to(router.get_center() + UP * 0.5)
        # "Manager holds up a sign" - Bias appears
        self.play(Write(bias_text), run_time=1)
        # Move Bias to the Idle Expert's score
        bias_val = MathTex(r"+ 1.5", color=YELLOW).next_to(score_2, RIGHT, buff=0.1)
        self.play(
            Transform(bias_text, bias_val),
            run_time=2,
            rate_func=smooth
        )
        # 5. CALCULATION AND SELECTION
        # Update the score visually
        combined_score = MathTex(r"2.4", color=GREEN).move_to(score_2.get_center())
        # Visual equation transformation: 0.9 + 1.5 -> 2.4
        self.play(
            ReplacementTransform(VGroup(score_2, bias_text), combined_score),
            run_time=1.5
        )
        # Show comparison: 2.4 is now > 2.1 and 1.8
        # Dim the others, highlight the winner
        self.play(
            score_1.animate.set_opacity(0.3),
            score_3.animate.set_opacity(0.3),
            combined_score.animate.scale(1.5),
            expert_2.animate.set_fill(GREEN, opacity=0.3),
            run_time=1.5
        )
        # 6. ROUTING
        # Token moves to the boosted expert
        path = Line(router.get_center(), expert_2.get_bottom())
        self.play(
            MoveAlongPath(token, path),
            run_time=2,
            rate_func=smooth
        )
        # 7. EXPLANATION TEXT (The "Why")
        # "Nudging without altering objective"
        explanation = MathTex(
            r"\text{Score} + \text{Bias} \rightarrow \text{Balanced Load}",
            color=BLUE_B
        ).scale(0.8).move_to(DOWN * 2.5)
        self.play(Write(explanation), run_time=2)
        # Hold for final narration
        self.wait(3)
        # Cleanup
        self.play(
            FadeOut(VGroup(router_group, experts, labels, score_1, score_3, combined_score, token, explanation)),
            run_time=1
        )
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 26.972
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
