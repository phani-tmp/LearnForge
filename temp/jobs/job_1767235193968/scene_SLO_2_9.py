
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
        # ASSETS & SETUP
        # ---------------------------------------------------------
        # 1. The Turmeric Art (Result of experiment)
        # Yellow paper
        paper = Rectangle(width=3.5, height=4.5, color=GOLD, fill_opacity=1)
        paper.set_stroke(color=ORANGE, width=2)
        # The Red Flower (painted with soap)
        # Constructing a geometric flower using Ellipses
        petals = VGroup()
        for angle in np.linspace(0, PI, 4, endpoint=False):
            petal = Ellipse(width=0.6, height=2.0, color=RED, fill_opacity=0.9)
            petal.rotate(angle)
            petals.add(petal)
        flower_center = Circle(radius=0.25, color=MAROON, fill_opacity=1)
        flower = VGroup(petals, flower_center).move_to(paper.get_center())
        turmeric_art = VGroup(paper, flower)
        # 2. Summary Text
        # Using MathTex for chemical logic as requested
        title_text = Text("Natural Indicators", font_size=36, color=YELLOW)
        point_1 = Text("1. Turmeric (Pasupu)", font_size=28, color=WHITE)
        # Chemical reaction logic
        reaction_eq = MathTex(
            r"\text{Turmeric} + \text{Base (Soap)} \rightarrow \text{Red Color}",
            font_size=32
        )
        # Color the parts of the equation
        reaction_eq.set_color_by_tex("Turmeric", YELLOW)
        reaction_eq.set_color_by_tex("Red", RED)
        summary_group = VGroup(title_text, point_1, reaction_eq).arrange(DOWN, buff=0.5)
        # 3. Teacher Character (Geometric)
        head = Circle(radius=0.4, color=WHITE, fill_opacity=0)
        body = Line(head.get_bottom(), head.get_bottom() + DOWN * 1.5, color=WHITE)
        # Arms
        left_arm = Line(body.get_top() + DOWN*0.2, body.get_top() + DOWN*0.8 + LEFT*0.5, color=WHITE)
        right_arm = Line(body.get_top() + DOWN*0.2, body.get_top() + DOWN*0.2 + RIGHT*0.8, color=WHITE) # Waving arm
        legs = VGroup(
            Line(body.get_bottom(), body.get_bottom() + DOWN*0.8 + LEFT*0.3, color=WHITE),
            Line(body.get_bottom(), body.get_bottom() + DOWN*0.8 + RIGHT*0.3, color=WHITE)
        )
        teacher = VGroup(head, body, left_arm, right_arm, legs)
        # 4. Litmus Preview Assets
        next_topic_text = Text("Next Topic: Litmus Paper", font_size=40, color=TEAL)
        blue_litmus = Rectangle(width=1, height=3, color=BLUE, fill_opacity=0.8)
        red_litmus = Rectangle(width=1, height=3, color=RED, fill_opacity=0.8)
        litmus_group = VGroup(blue_litmus, red_litmus).arrange(RIGHT, buff=1)
        # ---------------------------------------------------------
        # ANIMATION SEQUENCE (Total ~27s)
        # ---------------------------------------------------------
        # PART 1: SHOW RESULT (0s - 7s)
        # Narration: "So pillalu, manam eeroju 'Sahaja Suchikalu' gurinchi nerchukunnam."
        turmeric_art.move_to(ORIGIN)
        self.play(
            DrawBorderThenFill(paper, rate_func=linear),
            run_time=1.5
        )
        self.play(
            FadeIn(flower, scale=0.5, rate_func=smooth),
            run_time=1.5
        )
        self.wait(1)
        # Move art to left to make room for text
        self.play(
            turmeric_art.animate.to_edge(LEFT, buff=1),
            run_time=1.5,
            rate_func=smooth
        )
        # PART 2: SUMMARY POINTS (7s - 14s)
        # Narration: "Pasupu dwara manam edaina padartham lo soap (base) undo ledo telusukovachu."
        summary_group.next_to(turmeric_art, RIGHT, buff=1)
        self.play(Write(title_text), run_time=1.5)
        self.play(FadeIn(point_1, shift=RIGHT), run_time=1.5)
        self.play(Write(reaction_eq), run_time=2)
        self.wait(1)
        # PART 3: TEACHER GOODBYE (14s - 20s)
        # Narration: "Next video lo manam 'Litmus Paper' gurinchi telusukundam!"
        # Fade out art and text to bring in teacher
        self.play(
            FadeOut(turmeric_art),
            FadeOut(summary_group),
            run_time=1
        )
        teacher.move_to(ORIGIN + DOWN)
        self.play(Create(teacher), run_time=1.5)
        # Waving animation
        # Pivot point for arm is the start of the line (shoulder)
        shoulder = right_arm.get_start()
        for _ in range(2):
            self.play(
                Rotate(right_arm, angle=PI/3, about_point=shoulder, rate_func=smooth),
                run_time=0.6
            )
            self.play(
                Rotate(right_arm, angle=-PI/3, about_point=shoulder, rate_func=smooth),
                run_time=0.6
            )
        # PART 4: LITMUS PREVIEW (20s - 27s)
        self.play(FadeOut(teacher), run_time=1)
        next_topic_text.to_edge(UP)
        litmus_group.move_to(ORIGIN)
        self.play(Write(next_topic_text), run_time=1.5)
        self.play(
            GrowFromCenter(blue_litmus),
            GrowFromCenter(red_litmus),
            run_time=1.5
        )
        # Subtle floating effect for litmus
        self.play(
            blue_litmus.animate.shift(UP * 0.2),
            red_litmus.animate.shift(DOWN * 0.2),
            rate_func=linear,
            run_time=2
        )
        self.wait(1)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 27.02
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
