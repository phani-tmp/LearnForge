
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
                # Scene 4: Balancing the Load: The Auxiliary-Loss-Free Strategy for Expert Routing - Part 1
        # Setup: The General Manager (Dense Model)
        # Visual: A large, singular blue circle representing a dense model.
        general_manager = Circle(radius=2.5, color=BLUE, fill_opacity=0.2).set_stroke(BLUE_E, width=4)
        gm_label = MathTex(r"\text{General Manager}", font_size=48).move_to(general_manager)
        gm_group = VGroup(general_manager, gm_label)
        # Animation 1: Intro (0s - 3s)
        self.play(DrawBorderThenFill(general_manager), Write(gm_label), run_time=2, rate_func=smooth)
        self.wait(1)
        # Transition to Mixture of Experts (MoE)
        # Visual: The large circle splits into a grid of smaller circles (Experts).
        experts = VGroup()
        rows, cols = 4, 6  # 24 experts
        for i in range(rows * cols):
            expert = Circle(radius=0.4, color=TEAL, fill_opacity=0.3).set_stroke(TEAL_E, width=2)
            experts.add(expert)
        experts.arrange_in_grid(rows=rows, cols=cols, buff=0.4)
        # Animation 2: The Split (3s - 7s)
        # Narration alignment: "Imagine a massive company..."
        self.play(
            ReplacementTransform(gm_group, experts),
            run_time=3,
            rate_func=smooth
        )
        self.wait(1)
        # Labeling Specific Experts
        # Visual: Highlight specific nodes as 'Math', 'Code', 'Language'
        # Indices chosen for visual separation
        idx_math = 0   # Top Left
        idx_code = 14  # Middle Right
        idx_lang = 21  # Bottom Middle
        expert_math = experts[idx_math]
        expert_code = experts[idx_code]
        expert_lang = experts[idx_lang]
        # Create Icons/Labels
        label_math = MathTex(r"\int", color=WHITE, font_size=32).move_to(expert_math)
        label_code = MathTex(r"\texttt{</>}", color=WHITE, font_size=24).move_to(expert_code)
        label_lang = MathTex(r"\text{Aa}", color=WHITE, font_size=32).move_to(expert_lang)
        # Animation 3: Specialization (7s - 11s)
        # Narration alignment: "...specialized experts."
        self.play(
            expert_math.animate.set_color(BLUE).set_fill(opacity=0.8),
            FadeIn(label_math),
            expert_code.animate.set_color(GREEN).set_fill(opacity=0.8),
            FadeIn(label_code),
            expert_lang.animate.set_color(YELLOW).set_fill(opacity=0.8),
            FadeIn(label_lang),
            run_time=2,
            rate_func=smooth
        )
        self.wait(2)
        # Routing Data Packets
        # Visual: Packets appear on the left and fly to their respective experts
        packet_math = Square(side_length=0.4, color=BLUE, fill_opacity=1).move_to(LEFT * 6 + UP * 2)
        packet_code = Square(side_length=0.4, color=GREEN, fill_opacity=1).move_to(LEFT * 6)
        packet_lang = Square(side_length=0.4, color=YELLOW, fill_opacity=1).move_to(LEFT * 6 + DOWN * 2)
        # Add text to packets
        txt_math = MathTex(r"x^2", font_size=24, color=WHITE).move_to(packet_math)
        txt_code = MathTex(r"{}", font_size=24, color=WHITE).move_to(packet_code)
        txt_lang = MathTex(r"Hi", font_size=24, color=WHITE).move_to(packet_lang)
        group_math = VGroup(packet_math, txt_math)
        group_code = VGroup(packet_code, txt_code)
        group_lang = VGroup(packet_lang, txt_lang)
        # Animation 4: The Routing (11s - 16s)
        # Narration alignment: "Ideally, different requests go to different experts..."
        self.play(
            FadeIn(group_math, shift=RIGHT),
            FadeIn(group_code, shift=RIGHT),
            FadeIn(group_lang, shift=RIGHT),
            run_time=1
        )
        self.play(
            group_math.animate.move_to(expert_math.get_center()),
            group_code.animate.move_to(expert_code.get_center()),
            group_lang.animate.move_to(expert_lang.get_center()),
            run_time=3,
            rate_func=linear
        )
        # Processing/Absorption Effect (16s - 19s)
        self.play(
            FadeOut(group_math),
            FadeOut(group_code),
            FadeOut(group_lang),
            expert_math.animate.scale(1.2),
            expert_code.animate.scale(1.2),
            expert_lang.animate.scale(1.2),
            run_time=0.5
        )
        self.play(
            expert_math.animate.scale(1/1.2),
            expert_code.animate.scale(1/1.2),
            expert_lang.animate.scale(1/1.2),
            run_time=0.5
        )
        self.wait(2)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 19.292
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
