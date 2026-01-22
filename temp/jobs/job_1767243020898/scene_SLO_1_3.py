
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
                # Scene 1: Introduction to Tastes and Natural Indicators - Part 3
        # Narration: "Magic chusara! Pacha rangu paper mida erra rangu puvvu vachindi..."
        # 1. SETUP: Turmeric Paper Experiment
        # Create the yellow paper
        paper = Rectangle(width=4.0, height=5.0, color=YELLOW, fill_opacity=0.3, stroke_color=YELLOW_E)
        paper_border = Rectangle(width=4.0, height=5.0, color=YELLOW_E, stroke_width=4)
        paper_group = VGroup(paper, paper_border)
        # Create the red flower path (Parametric Rose Curve)
        # r = cos(k * theta), k=4 for 8 petals, or k=2.5 for 5 petals. Let's use k=2 (4 petals) for simplicity.
        def flower_func(t):
            k = 2
            r = 1.5 * np.cos(k * t)
            return np.array([r * np.cos(t), r * np.sin(t), 0])
        flower_path = ParametricFunction(
            flower_func, 
            t_range=[0, 2 * PI], 
            color=RED, 
            stroke_width=8
        ).move_to(paper.get_center())
        # Paintbrush representation (Simple visual metaphor)
        brush_handle = Line(ORIGIN, UP * 1.5, color=GREY, stroke_width=6)
        brush_tip = Rectangle(width=0.3, height=0.4, color=ORANGE, fill_opacity=1).next_to(brush_handle, DOWN, buff=0)
        brush = VGroup(brush_handle, brush_tip).rotate(PI/4)
        brush.move_to(flower_path.get_start())
        # 2. ANIMATION: Drawing the Flower (0s - 5s)
        self.play(FadeIn(paper_group), run_time=1)
        self.play(FadeIn(brush), run_time=0.5)
        # Animate brush following the path while creating the line
        self.play(
            Create(flower_path, rate_func=linear),
            MoveAlongPath(brush, flower_path, rate_func=linear),
            run_time=3.5
        )
        self.play(FadeOut(brush), run_time=0.5)
        # 3. TRANSITION: Split Screen (5s - 7s)
        # Group the paper experiment and move left
        turmeric_exp = VGroup(paper_group, flower_path)
        self.play(
            turmeric_exp.animate.scale(0.6).to_edge(LEFT, buff=1),
            run_time=1.5,
            rate_func=smooth
        )
        # 4. SETUP: Shirt and Stain Experiment
        # Geometric Shirt Construction
        shirt_body = Rectangle(width=2.5, height=3, color=WHITE, fill_opacity=0.2, stroke_color=WHITE)
        left_sleeve = Rectangle(width=0.8, height=1, color=WHITE, fill_opacity=0.2).next_to(shirt_body, LEFT, buff=0, aligned_edge=UP).rotate(PI/6, about_point=shirt_body.get_corner(UL))
        right_sleeve = Rectangle(width=0.8, height=1, color=WHITE, fill_opacity=0.2).next_to(shirt_body, RIGHT, buff=0, aligned_edge=UP).rotate(-PI/6, about_point=shirt_body.get_corner(UR))
        shirt_group = VGroup(shirt_body, left_sleeve, right_sleeve)
        shirt_group.move_to(RIGHT * 3.5)
        # The Stain (Irregular shape using circles)
        stain_c1 = Circle(radius=0.3, color=YELLOW, fill_opacity=0.8, stroke_width=0).move_to(shirt_body.get_center() + UP*0.5)
        stain_c2 = Circle(radius=0.25, color=YELLOW, fill_opacity=0.8, stroke_width=0).move_to(stain_c1.get_center() + DR*0.3)
        stain_c3 = Circle(radius=0.2, color=YELLOW, fill_opacity=0.8, stroke_width=0).move_to(stain_c1.get_center() + DL*0.2)
        stain = VGroup(stain_c1, stain_c2, stain_c3)
        # The Soap
        soap = RoundedRectangle(corner_radius=0.2, width=1.2, height=0.8, color=BLUE_B, fill_opacity=0.9)
        soap_text = MathTex(r"\text{Soap}", color=BLACK, font_size=24).move_to(soap.get_center())
        soap_group = VGroup(soap, soap_text).next_to(shirt_group, UP, buff=0.5)
        # 5. ANIMATION: Soap Reaction (7s - 12s)
        self.play(
            FadeIn(shirt_group),
            FadeIn(stain),
            FadeIn(soap_group),
            run_time=1.5
        )
        # Move soap to stain
        self.play(soap_group.animate.move_to(stain.get_center()), run_time=1, rate_func=smooth)
        # Rubbing motion (Wiggle)
        self.play(
            soap_group.animate.shift(RIGHT * 0.2),
            rate_func=linear, run_time=0.2
        )
        self.play(
            soap_group.animate.shift(LEFT * 0.4),
            stain.animate.set_color(RED), # Chemical reaction happens here
            rate_func=linear, run_time=0.5
        )
        self.play(
            soap_group.animate.shift(RIGHT * 0.2),
            rate_func=linear, run_time=0.2
        )
        # Move soap away to reveal result
        self.play(soap_group.animate.next_to(shirt_body, DOWN, buff=0.5), run_time=1)
        # 6. CONCLUSION: Text Overlay (12s - 15.38s)
        # Explanation Text
        reaction_text = MathTex(
            r"\text{Turmeric (Indicator)} + \text{Base (Soap)} \rightarrow \text{Red Color}",
            font_size=36
        ).to_edge(DOWN, buff=0.5)
        reaction_label = MathTex(r"\text{Chemical Reaction}", color=GOLD, font_size=48)
        reaction_label.next_to(reaction_text, UP, buff=0.3)
        self.play(
            Write(reaction_label),
            FadeIn(reaction_text),
            run_time=2
        )
        self.wait(1.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 15.38
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
