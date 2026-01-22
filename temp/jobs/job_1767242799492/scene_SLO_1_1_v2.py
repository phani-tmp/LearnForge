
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
                # 1. Setup Scene Background and Table
                # A simple line representing the table surface
                table_line = Line(start=LEFT * 7, end=RIGHT * 7).shift(DOWN * 2)
                table_line.set_color(GREY)
                # 2. Define Food Objects (Geometric Abstractions)
                # --- Sweet Laddu (Geometry: Stack of Gold Circles) ---
                laddu_1 = Circle(radius=0.6, color=GOLD, fill_opacity=1).set_stroke(width=0)
                laddu_2 = Circle(radius=0.6, color=GOLD, fill_opacity=1).set_stroke(width=0).shift(RIGHT * 0.8)
                laddu_3 = Circle(radius=0.6, color=GOLD, fill_opacity=1).set_stroke(width=0).shift(UP * 0.7 + RIGHT * 0.4)
                # Texture for Laddu (dots)
                # Ensure numpy is used for random positioning
                texture_dots = VGroup(*[
                    Dot(point=laddu_1.get_center() + np.array([np.random.uniform(-0.4, 0.4), np.random.uniform(-0.4, 0.4), 0]), 
                        radius=0.05, color=ORANGE) 
                    for _ in range(15)
                ])
                texture_dots_2 = texture_dots.copy().shift(RIGHT * 0.8)
                texture_dots_3 = texture_dots.copy().shift(UP * 0.7 + RIGHT * 0.4)
                laddu_group = VGroup(laddu_1, laddu_2, laddu_3, texture_dots, texture_dots_2, texture_dots_3)
                laddu_group.move_to(ORIGIN)
                # Label for Sweet
                label_sweet = MathTex(r"\text{Sweet (Teepi)}", color=GOLD).next_to(laddu_group, UP)
                # --- Sour Lemon/Tamarind (Geometry: Yellow Ellipse) ---
                lemon_body = Ellipse(width=2.0, height=1.5, color=YELLOW, fill_opacity=0.9)
                lemon_tip_left = Triangle().scale(0.15).rotate(PI/2).next_to(lemon_body, LEFT, buff=-0.2).set_color(YELLOW).set_fill(YELLOW, 1)
                lemon_tip_right = Triangle().scale(0.15).rotate(-PI/2).next_to(lemon_body, RIGHT, buff=-0.2).set_color(YELLOW).set_fill(YELLOW, 1)
                lemon_group = VGroup(lemon_body, lemon_tip_left, lemon_tip_right).move_to(ORIGIN)
                # Label for Sour
                label_sour = MathTex(r"\text{Sour (Pullaga)}", color=YELLOW).next_to(lemon_group, UP)
                # --- Bitter Gourd (Geometry: Spiky Green Ellipse) ---
                gourd_body = Ellipse(width=2.5, height=1.0, color=GREEN, fill_opacity=1)
                # Create ridges/bumps
                ridges = VGroup()
                for i in range(5):
                    # Fixed: DARK_GREEN is not defined, using GREEN_E instead
                    ridge = Ellipse(width=2.2, height=0.15, color=GREEN_E, fill_opacity=0.6).shift(UP * (i*0.15 - 0.3))
                    ridges.add(ridge)
                gourd_group = VGroup(gourd_body, ridges).move_to(ORIGIN)
                # Label for Bitter
                label_bitter = MathTex(r"\text{Bitter (Chedu)}", color=GREEN).next_to(gourd_group, UP)
                # --- Main Title ---
                main_title = MathTex(r"\text{Ruchulu (Tastes)}").scale(1.2).to_edge(UP)
                # Fixed: Typo SurroundingRectangleangle -> SurroundingRectangle
                main_title_bg = SurroundingRectangle(main_title, color=BLACK, fill_opacity=0.7)
                title_group = VGroup(main_title_bg, main_title)
                # 3. Animation Sequence (Total ~15s)
                # Scene Start: Table (1s)
                self.play(Create(table_line), run_time=1, rate_func=smooth)
                # Part 1: Sweet (Laddu) (4s)
                self.play(
                    FadeIn(laddu_group, shift=UP),
                    Write(label_sweet),
                    run_time=2,
                    rate_func=smooth
                )
                self.wait(1)
                # Move Laddu to the left to make space
                self.play(
                    laddu_group.animate.scale(0.7).next_to(table_line, UP, buff=0).shift(LEFT * 4),
                    FadeOut(label_sweet),
                    run_time=1,
                    rate_func=smooth
                )
                # Part 2: Sour (Lemon) (4s)
                self.play(
                    GrowFromCenter(lemon_group),
                    Write(label_sour),
                    run_time=2,
                    rate_func=smooth
                )
                self.wait(1)
                # Move Lemon to center
                self.play(
                    lemon_group.animate.scale(0.7).next_to(table_line, UP, buff=0.2),
                    FadeOut(label_sour),
                    run_time=1,
                    rate_func=smooth
                )
                # Part 3: Bitter (Gourd) (4s)
                self.play(
                    FadeIn(gourd_group, scale=0.5),
                    Write(label_bitter),
                    run_time=2,
                    rate_func=smooth
                )
                self.wait(1)
                # Move Gourd to right
                self.play(
                    gourd_group.animate.scale(0.7).next_to(table_line, UP, buff=0.2).shift(RIGHT * 4),
                    FadeOut(label_bitter),
                    run_time=1,
                    rate_func=smooth
                )
                # Part 4: Conclusion / Montage (2s)
                # Show main title overlay
                self.play(
                    FadeIn(title_group, shift=DOWN),
                    run_time=1.5,
                    rate_func=smooth
                )
                # Slight wiggle to emphasize the variety
                self.play(
                    laddu_group.animate.shift(UP * 0.2),
                    lemon_group.animate.shift(UP * 0.2),
                    gourd_group.animate.shift(UP * 0.2),
                    rate_func=linear,
                    run_time=0.25
                )
                self.play(
                    laddu_group.animate.shift(DOWN * 0.2),
                    lemon_group.animate.shift(DOWN * 0.2),
                    gourd_group.animate.shift(DOWN * 0.2),
                    rate_func=linear,
                    run_time=0.25
                )
                self.wait(0.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 5
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
