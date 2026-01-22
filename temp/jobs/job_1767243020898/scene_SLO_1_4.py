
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
                # Scene 1: Introduction to Tastes and Natural Indicators (Turmeric Experiment) - Part 4
        # 1. SETUP OBJECTS
        # Representation of Turmeric Powder (Abstract geometric pile)
        turmeric_base = Ellipse(width=3.5, height=1.5, color=GOLD, fill_opacity=1.0)
        turmeric_particles = VGroup(*[
            Circle(radius=0.1, color=GOLD_E, fill_opacity=0.6).move_to(
                turmeric_base.get_center() + np.array([np.random.uniform(-1.5, 1.5), np.random.uniform(-0.5, 0.5), 0])
            ) for _ in range(15)
        ])
        turmeric_group = VGroup(turmeric_base, turmeric_particles).move_to(DOWN * 1.5)
        # Labels
        label_turmeric = MathTex(r"\text{Turmeric (Pasupu)}", color=YELLOW).next_to(turmeric_group, DOWN)
        label_indicator = MathTex(r"\text{Natural Indicator}", color=WHITE).next_to(turmeric_group, UP)
        # Lime Water Drop
        drop = Circle(radius=0.15, color=TEAL_A, fill_opacity=0.8).move_to(UP * 2.5)
        label_lime = MathTex(r"\text{Lime Water}", color=TEAL).next_to(drop, RIGHT)
        drop_group = VGroup(drop, label_lime)
        # Reaction Result (Red Turmeric)
        turmeric_red_base = Ellipse(width=3.5, height=1.5, color=RED_E, fill_opacity=1.0).move_to(turmeric_group.get_center())
        turmeric_red_particles = VGroup(*[
            Circle(radius=0.1, color=RED, fill_opacity=0.6).move_to(
                turmeric_red_base.get_center() + np.array([np.random.uniform(-1.5, 1.5), np.random.uniform(-0.5, 0.5), 0])
            ) for _ in range(15)
        ])
        turmeric_red_group = VGroup(turmeric_red_base, turmeric_red_particles)
        # Definition Text
        def_title = MathTex(r"\textbf{INDICATOR}", color=YELLOW).move_to(UP * 2)
        def_body = MathTex(
            r"\text{Substances that change color}",
            r"\\",
            r"\text{when mixed with other substances.}"
        ).next_to(def_title, DOWN)
        definition_group = VGroup(def_title, def_body).scale(0.9)
        box = SurroundingRectangle(definition_group, color=BLUE, buff=0.5)
        # 2. ANIMATION SEQUENCE
        # Part 1: Introduce Turmeric (0s - 4s)
        self.play(
            FadeIn(turmeric_group, shift=UP),
            Write(label_turmeric),
            run_time=2,
            rate_func=smooth
        )
        self.play(
            Write(label_indicator),
            run_time=2
        )
        # Part 2: The Experiment (Lime Water Drop) (4s - 9s)
        self.play(FadeIn(drop_group, shift=DOWN), run_time=1)
        self.wait(0.5)
        # Animate drop falling
        self.play(
            drop.animate.move_to(turmeric_group.get_center()),
            FadeOut(label_lime),
            run_time=1.5,
            rate_func=linear
        )
        # Chemical Reaction: Flash and Color Change
        self.play(
            FadeOut(drop),
            ReplacementTransform(turmeric_group, turmeric_red_group),
            Flash(turmeric_red_group, color=RED, line_length=0.5),
            run_time=1.5
        )
        # Update Label to reflect change
        label_reaction = MathTex(r"\text{Color Change: Red}", color=RED).next_to(turmeric_red_group, DOWN)
        self.play(
            ReplacementTransform(label_turmeric, label_reaction),
            run_time=1
        )
        # Part 3: Definition (9s - 14.3s)
        self.play(
            FadeOut(turmeric_red_group),
            FadeOut(label_reaction),
            FadeOut(label_indicator),
            run_time=1
        )
        self.play(
            Create(box),
            Write(definition_group),
            run_time=3
        )
        self.wait(1.3)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 14.3
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
