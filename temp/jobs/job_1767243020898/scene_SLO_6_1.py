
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
                # 1. SETUP & BACKGROUND
        # A kitchen counter line
        counter = Line(start=LEFT * 7, end=RIGHT * 7).shift(DOWN * 2)
        counter.set_color(GREY)
        # 2. CREATE OBJECTS
        # --- The Student (Simple Geometric Style) ---
        head = Circle(radius=0.4, color=WHITE).shift(LEFT * 5 + UP * 0.5)
        body = Line(head.get_bottom(), head.get_bottom() + DOWN * 1.5)
        legs = VGroup(
            Line(body.get_end(), body.get_end() + DL * 0.8),
            Line(body.get_end(), body.get_end() + DR * 0.8)
        )
        arms = Line(body.get_center() + LEFT * 0.5, body.get_center() + RIGHT * 0.5)
        student = VGroup(head, body, legs, arms)
        # --- Glass Jar (Safe) ---
        glass_rect = RoundedRectangle(corner_radius=0.1, height=2, width=1.2)
        glass_rect.set_color(BLUE_A).set_fill(BLUE, opacity=0.2)
        glass_lid = Rectangle(height=0.2, width=1.3).set_color(GREY).set_fill(GREY, opacity=1)
        glass_lid.next_to(glass_rect, UP, buff=0)
        # Pickle content (Glass)
        glass_pickle = Rectangle(height=1.5, width=1.1).set_color(ORANGE).set_fill(ORANGE, opacity=0.6)
        glass_pickle.move_to(glass_rect.get_bottom() + UP * 0.75)
        glass_group = VGroup(glass_pickle, glass_rect, glass_lid).shift(LEFT * 2 + DOWN * 0.9)
        glass_label = Text("Glass", font_size=20).next_to(glass_group, UP)
        # --- Ceramic Jar (Safe) ---
        ceramic_rect = RoundedRectangle(corner_radius=0.3, height=2, width=1.4)
        ceramic_rect.set_color(WHITE).set_fill(WHITE, opacity=1) # Opaque
        ceramic_lid = Ellipse(width=1.5, height=0.4).set_color(TEAL).set_fill(TEAL, opacity=1)
        ceramic_lid.next_to(ceramic_rect, UP, buff=-0.1)
        # Pickle content (Ceramic - Hidden inside, but logic exists)
        ceramic_group = VGroup(ceramic_rect, ceramic_lid).shift(ORIGIN + DOWN * 0.9)
        ceramic_label = Text("Porcelain", font_size=20).next_to(ceramic_group, UP)
        # --- Copper Bowl (Unsafe) ---
        # Using Arc for bowl shape
        bowl_arc = Arc(radius=1.0, start_angle=PI, angle=PI).set_color(GOLD)
        bowl_fill = Sector(outer_radius=1.0, start_angle=PI, angle=PI).set_color(GOLD_E).set_fill(GOLD_E, opacity=0.4)
        bowl_rim = Line(LEFT, RIGHT).scale(1.0).set_color(GOLD).move_to(bowl_arc.get_top())
        # Pickle content (Copper) - Starts Orange, turns Green later
        bowl_pickle = Sector(outer_radius=0.9, start_angle=PI, angle=PI).set_color(ORANGE).set_fill(ORANGE, opacity=0.8)
        bowl_pickle.move_to(bowl_arc.get_arc_center())
        copper_group = VGroup(bowl_fill, bowl_pickle, bowl_arc, bowl_rim).shift(RIGHT * 3 + DOWN * 1)
        copper_label = Text("Copper/Brass", font_size=20).next_to(copper_group, UP, buff=0.5)
        # 3. ANIMATION SEQUENCE (Total ~14.2s)
        # [0-2s] Intro: Show counter and student
        self.play(
            Create(counter),
            FadeIn(student),
            run_time=2,
            rate_func=smooth
        )
        # [2-5s] Show Safe Containers
        self.play(
            FadeIn(glass_group),
            FadeIn(ceramic_group),
            Write(glass_label),
            Write(ceramic_label),
            run_time=3,
            rate_func=smooth
        )
        # [5-8s] Show Unsafe Container & Question
        question_mark = MathTex("?").scale(2).next_to(student, UP)
        self.play(
            FadeIn(copper_group),
            Write(copper_label),
            FadeIn(question_mark),
            run_time=3,
            rate_func=linear
        )
        # [8-11s] The Reaction (Chemistry Visualization)
        # Pickle in copper turns green (toxic salt formation)
        toxic_pickle = bowl_pickle.copy().set_color(GREEN_E).set_fill(GREEN_E, opacity=0.9)
        # Equation appearing above
        reaction_eq = MathTex(r"\text{Acid} + \text{Metal} \rightarrow \text{Toxic Salt} + H_2")
        reaction_eq.scale(0.7).to_edge(UP).set_color(RED)
        self.play(
            Transform(bowl_pickle, toxic_pickle),
            FadeOut(question_mark),
            Write(reaction_eq),
            run_time=3,
            rate_func=smooth
        )
        # [11-14.25s] Safety Warning (Cross Mark)
        cross = Cross(copper_group).set_color(RED).scale(1.2)
        check_glass = MathTex(r"\checkmark").set_color(GREEN).move_to(glass_group.get_center()).scale(2)
        check_ceramic = MathTex(r"\checkmark").set_color(GREEN).move_to(ceramic_group.get_center()).scale(2)
        self.play(
            Create(cross),
            FadeIn(check_glass),
            FadeIn(check_ceramic),
            run_time=3.25,
            rate_func=smooth
        )
        self.wait(0.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 14.252
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
