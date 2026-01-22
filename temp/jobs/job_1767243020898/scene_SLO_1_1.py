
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
            # SCENE CONFIGURATION
            # Duration Goal: ~18 seconds
            # Theme: Indian Foods, Tastes, Color Change, Intro Title
            # ---------------------------------------------------------
            # 1. VISUALIZATION OF FOODS (Geometric Abstractions)
            # Lemon Rice (Yellow Mound)
            plate = Circle(radius=1.5, color=WHITE, fill_opacity=0.1)
            rice_mound = Circle(radius=1.2, color=YELLOW, fill_opacity=1).move_to(plate)
            rice_grains = VGroup(*[
                Dot(color=GOLD).move_to(rice_mound.get_center() + np.random.uniform(-0.8, 0.8, 3))
                for _ in range(15)
            ])
            lemon_rice_group = VGroup(plate, rice_mound, rice_grains).shift(DOWN * 1.5)
            # Pickle (Red Jar/Shape)
            jar_body = Rectangle(width=1.0, height=1.2, color=RED, fill_opacity=0.8)
            jar_lid = Rectangle(width=1.2, height=0.3, color=GREY, fill_opacity=1).next_to(jar_body, UP, buff=0)
            pickle_group = VGroup(jar_body, jar_lid).next_to(lemon_rice_group, LEFT, buff=1.5).shift(UP * 0.5)
            # Sweets (Gold/White Spheres)
            sweet_1 = Circle(radius=0.4, color=GOLD, fill_opacity=1)
            sweet_2 = Circle(radius=0.4, color=GOLD, fill_opacity=1).next_to(sweet_1, RIGHT, buff=-0.2).shift(DOWN*0.2)
            sweet_3 = Circle(radius=0.4, color=GOLD, fill_opacity=1).next_to(sweet_1, UP, buff=-0.2)
            sweets_group = VGroup(sweet_1, sweet_2, sweet_3).next_to(lemon_rice_group, RIGHT, buff=1.5).shift(UP * 0.5)
            # Group all foods
            all_foods = VGroup(lemon_rice_group, pickle_group, sweets_group)
            # Labels (Tastes) using MathTex
            label_sour = MathTex(r"\text{Sour}", color=YELLOW).next_to(lemon_rice_group, UP)
            label_spicy = MathTex(r"\text{Spicy}", color=RED).next_to(pickle_group, UP)
            label_sweet = MathTex(r"\text{Sweet}", color=GOLD).next_to(sweets_group, UP)
            labels = VGroup(label_sour, label_spicy, label_sweet)
            # 2. ANIMATION: INTRODUCE FOODS (0s - 6s)
            # Narration: "Manam roju tine aharamlo enno rakala ruchulu untayi..."
            self.play(
                LaggedStart(
                    FadeIn(pickle_group, shift=DOWN),
                    FadeIn(lemon_rice_group, shift=UP),
                    FadeIn(sweets_group, shift=DOWN),
                    lag_ratio=0.3
                ),
                run_time=3,
                rate_func=smooth
            )
            self.play(
                Write(labels),
                run_time=2,
                rate_func=linear
            )
            self.wait(1)
            # 3. THE "CURIOUS STUDENT" & QUESTION (6s - 10s)
            # Abstract representation: A thinking bubble with a question mark
            # Narration: "Kani, konni padarthalu kalisinappudu rangu maradam meereppudaina chusara?"
            # Clear labels to make space
            self.play(FadeOut(labels), run_time=0.5)
            # Create a "reaction" visual
            # Isolate the Yellow Rice (Turmeric representation) and move to center
            reaction_circle = Circle(radius=1.5, color=YELLOW, fill_opacity=1).move_to(ORIGIN)
            self.play(
                ReplacementTransform(all_foods, reaction_circle),
                run_time=1.5,
                rate_func=smooth
            )
            # Add a "Base" drop (Soap water/Lime water representation)
            drop = Drop(color=BLUE, fill_opacity=0.8).scale(0.5).move_to(UP * 3)
            drop_label = MathTex(r"\text{Base}", color=BLUE).next_to(drop, RIGHT)
            self.play(
                FadeIn(drop),
                Write(drop_label),
                run_time=1
            )
            # Drop falls
            self.play(
                drop.animate.move_to(reaction_circle.get_center()),
                FadeOut(drop_label),
                run_time=1,
                rate_func=linear
            )
            # 4. COLOR CHANGE (10s - 14s)
            # Turmeric turns Red when mixed with Base
            red_circle = Circle(radius=1.5, color=RED_E, fill_opacity=1).move_to(ORIGIN)
            # Flash to emphasize change
            self.play(
                ReplacementTransform(VGroup(reaction_circle, drop), red_circle),
                Flash(ORIGIN, color=RED, line_length=0.5),
                run_time=1.5
            )
            question_text = MathTex(r"?", font_size=96, color=WHITE).move_to(red_circle)
            self.play(Write(question_text), run_time=1)
            self.wait(0.5)
            # 5. TITLE REVEAL (14s - 18s)
            # Narration: "Ee roju manam 'Acids and Bases' paathamlo..."
            title_top = MathTex(r"\text{Acids}", color=YELLOW).scale(1.5)
            title_mid = MathTex(r"\&").scale(1.2)
            title_bot = MathTex(r"\text{Bases}", color=BLUE).scale(1.5)
            title_group = VGroup(title_top, title_mid, title_bot).arrange(DOWN, buff=0.2)
            # Move the red circle away or fade out
            self.play(
                FadeOut(red_circle),
                FadeOut(question_text),
                run_time=0.5
            )
            self.play(
                Write(title_group),
                run_time=2,
                rate_func=smooth
            )
            # Add a box around title
            box = SurroundingRectangle(title_group, color=WHITE, buff=0.5)
            self.play(Create(box), run_time=1)
            self.wait(1)
        """Helper shape for a liquid drop"""
        def __init__(self, **kwargs):
            super().__init__(**kwargs)
            top = Point(UP)
            bottom = Point(DOWN)
            right = Point(RIGHT)
            left = Point(LEFT)
            # Create a tear-drop shape using bezier curves
            self.set_points_as_corners([top.get_location(), right.get_location(), bottom.get_location(), left.get_location()])
            self.make_smooth()
            # Adjusting the top point to be sharp
            self.set_points(
                Arc(start_angle=PI, angle=PI, radius=0.5).get_points()
            )
            # Simple triangle + arc approximation for stability
            triangle = Triangle().scale(0.5).rotate(PI)
            circle = Circle(radius=0.28).shift(DOWN*0.35)
            self.points = VGroup(triangle, circle).get_all_points()
            # Actual simple clean shape for Manim
            self.clear()
            self.add_points_as_corners([UP*0.5, RIGHT*0.3, DOWN*0.3, LEFT*0.3, UP*0.5])
            self.make_smooth()
            self.set_fill(kwargs.get("color", BLUE), opacity=kwargs.get("fill_opacity", 1))
            self.set_stroke(width=0)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 17.972
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
