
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
                # Scene 4: Chemical Indicators (Methyl Orange & Phenolphthalein)
        # Duration: ~16.1 seconds
        # 1. Setup Table and Background
        table_line = Line(start=LEFT * 7, end=RIGHT * 7, color=GREY, stroke_width=4).shift(DOWN * 2.5)
        title_en = Text("Chemical Indicators", font_size=42, color=TEAL).to_edge(UP)
        title_te = Text("(రసాయన సూచికలు)", font_size=32, color=WHITE).next_to(title_en, DOWN, buff=0.2)
        title_group = VGroup(title_en, title_te)
        # 2. Define Methyl Orange Bottle (Left)
        b1_body = RoundedRectangle(corner_radius=0.2, height=2.5, width=1.5, color=WHITE, stroke_width=2)
        b1_neck = Rectangle(height=0.8, width=0.6, color=WHITE, stroke_width=2)
        b1_neck.move_to(b1_body.get_top() + UP * 0.4)
        # Liquid (Gold/Orange)
        b1_liquid = RoundedRectangle(corner_radius=0.2, height=2.3, width=1.3, color=GOLD, fill_opacity=0.8, stroke_width=0)
        b1_liquid.move_to(b1_body.get_bottom() + UP * 1.25)
        b1_label = Text("Methyl\nOrange", font_size=18, color=BLACK).move_to(b1_liquid.get_center())
        bottle_mo = VGroup(b1_liquid, b1_body, b1_neck, b1_label).move_to(table_line.get_center() + LEFT * 2.5 + UP * 1.5)
        # 3. Define Phenolphthalein Bottle (Right)
        b2_body = b1_body.copy()
        b2_neck = b1_neck.copy()
        b2_neck.move_to(b2_body.get_top() + UP * 0.4)
        # Liquid (Clear/Greyish)
        b2_liquid = RoundedRectangle(corner_radius=0.2, height=2.3, width=1.3, color=GREY_A, fill_opacity=0.3, stroke_width=0)
        b2_liquid.move_to(b2_body.get_bottom() + UP * 1.25)
        b2_label = Text("Phenol-\nphthalein", font_size=18, color=WHITE).move_to(b2_liquid.get_center())
        bottle_ph = VGroup(b2_liquid, b2_body, b2_neck, b2_label).move_to(table_line.get_center() + RIGHT * 2.5 + UP * 1.5)
        # 4. Curious Student Character (Geometric Style)
        head = Circle(radius=0.5, color=WHITE, stroke_width=3)
        body_line = Line(head.get_bottom(), head.get_bottom() + DOWN * 1.8, color=WHITE, stroke_width=3)
        arms = VGroup(
            Line(body_line.get_top() + DOWN * 0.5, body_line.get_top() + DOWN * 0.5 + LEFT * 0.6 + UP * 0.3), # Left arm up (curious)
            Line(body_line.get_top() + DOWN * 0.5, body_line.get_top() + DOWN * 0.5 + RIGHT * 0.6 + DOWN * 0.3)
        ).set_stroke(width=3, color=WHITE)
        legs = VGroup(
            Line(body_line.get_bottom(), body_line.get_bottom() + DOWN * 1.0 + LEFT * 0.4),
            Line(body_line.get_bottom(), body_line.get_bottom() + DOWN * 1.0 + RIGHT * 0.4)
        ).set_stroke(width=3, color=WHITE)
        student = VGroup(head, body_line, arms, legs).move_to(ORIGIN).scale(0.8)
        student.move_to(table_line.get_center() + DOWN * 0.5) # Center bottom
        # Question Mark
        q_mark = MathTex("?").scale(2).set_color(YELLOW).next_to(head, UR, buff=0.1)
        # Acid/Base Text
        chem_text = MathTex(r"\text{Acid (} H^+ \text{) / Base (} OH^- \text{)}").scale(0.8).set_color(BLUE)
        chem_text.next_to(student, UP, buff=0.5)
        # --- ANIMATION SEQUENCE ---
        # 0s - 2s: Intro
        self.play(Create(table_line), Write(title_group), run_time=2, rate_func=smooth)
        # 2s - 6s: Create Bottles (Show outlines then fill liquid)
        self.play(
            Create(VGroup(b1_body, b1_neck)),
            Create(VGroup(b2_body, b2_neck)),
            run_time=1.5,
            rate_func=smooth
        )
        self.play(
            FadeIn(b1_liquid),
            FadeIn(b2_liquid),
            run_time=1.5,
            rate_func=linear
        )
        self.play(Write(b1_label), Write(b2_label), run_time=1.0)
        # 6s - 10s: Student Enters and looks curious
        self.play(FadeIn(student, shift=UP), run_time=1.5, rate_func=smooth)
        self.play(Write(q_mark), run_time=1.0)
        self.wait(1.5)
        # 10s - 14s: Explanation (Used for Acids/Bases)
        self.play(
            FadeOut(q_mark),
            bottle_mo.animate.shift(LEFT * 0.5),
            bottle_ph.animate.shift(RIGHT * 0.5),
            rate_func=smooth
        )
        self.play(Write(chem_text), run_time=2, rate_func=linear)
        # 14s - 16.1s: Hold and Fade
        self.wait(2.1)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 16.1
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
