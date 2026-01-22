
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
        # ASSETS SETUP
        # ---------------------------------------------------------
        # 1. The Chemical Bottle
        bottle_body = Rectangle(height=2.5, width=1.5, color=WHITE, fill_color=GREY_A, fill_opacity=0.3)
        bottle_neck = Rectangle(height=0.8, width=0.6, color=WHITE, fill_color=GREY_A, fill_opacity=0.3)
        bottle_neck.next_to(bottle_body, UP, buff=0)
        # Warning Label (Triangle with Exclamation)
        label_bg = Triangle(color=RED, fill_opacity=1).scale(0.5).move_to(bottle_body.get_center())
        label_mark = MathTex(r"!", color=WHITE).move_to(label_bg.get_center()).scale(0.8)
        # Skull approximation (Circle + Crossbones using lines) - Optional, but Exclamation is cleaner
        # Let's add a "Skull" feel by adding two small circles above the triangle if needed, 
        # but the Red Triangle is a universal danger sign. Let's stick to the Triangle for geometric clarity.
        bottle = VGroup(bottle_body, bottle_neck, label_bg, label_mark).move_to(DOWN * 1)
        # 2. The Student (Abstract Stick Figure)
        head = Circle(radius=0.4, color=WHITE, fill_opacity=1).move_to(UP * 1 + LEFT * 4)
        body = Line(head.get_bottom(), head.get_bottom() + DOWN * 1.5, color=WHITE)
        arm = Line(body.get_center() + UP * 0.2, body.get_center() + UP * 0.2 + RIGHT * 1.5 + UP * 0.5, color=WHITE)
        student = VGroup(head, body, arm)
        # 3. STOP Sign
        stop_octagon = RegularPolygon(n=8, color=RED, fill_opacity=1).scale(1.5)
        stop_text = Text("STOP", font_size=60, weight=BOLD, color=WHITE).move_to(stop_octagon)
        stop_sign = VGroup(stop_octagon, stop_text).move_to(ORIGIN)
        # 4. Indicators Text & Logic
        question_mark = MathTex(r"?", font_size=96, color=YELLOW).next_to(bottle, UP)
        indicator_text = Text("INDICATORS", font_size=64, color=TEAL, weight=BOLD).move_to(UP * 2)
        # 5. Demonstration Beaker
        beaker_glass = VGroup(
            Line(UL, DL), Line(DL, DR), Line(DR, UR)
        ).scale(1.5).set_color(GREY_B).move_to(DOWN * 0.5)
        # Liquid starts Clear/Water-like, turns Pink/Red
        liquid_rect = Rectangle(height=2, width=2.8, stroke_width=0, fill_color=BLUE_E, fill_opacity=0.6)
        liquid_rect.align_to(beaker_glass.get_bottom(), DOWN).move_to(beaker_glass.get_center(), coor_mask=np.array([1, 0, 0]))
        dropper = VGroup(
            Rectangle(height=1, width=0.2, fill_color=GREY, fill_opacity=1),
            Triangle(fill_color=GREY, fill_opacity=1).scale(0.15).rotate(PI).next_to(ORIGIN, DOWN, buff=0)
        ).move_to(beaker_glass.get_top() + UP * 1)
        drop = Circle(radius=0.1, color=YELLOW, fill_opacity=1).move_to(dropper.get_bottom())
        # ---------------------------------------------------------
        # ANIMATION SEQUENCE
        # ---------------------------------------------------------
        # PART 1: The Dangerous Act (0s - 6s)
        # Narration: "Ayite, anni padarthalanu manam notito ruchi chusi cheppagalama? Cheppakudadu!"
        self.play(FadeIn(bottle), FadeIn(student), run_time=1.5)
        # Student reaches for bottle
        self.play(
            student.animate.shift(RIGHT * 2),
            rate_func=linear,
            run_time=2
        )
        # STOP Intervention
        self.play(
            FadeIn(stop_sign, scale=0.5),
            rate_func=smooth,
            run_time=0.5
        )
        self.play(Flash(stop_sign, color=RED, line_length=0.5), run_time=1)
        self.wait(1)
        # PART 2: The Question (6s - 13s)
        # Narration: "Endukante konni chemicals pramadakaram. Mari avi Acid ah leka Base ah ani ela kanukkovali?"
        # Fade out student and stop sign, focus on bottle
        self.play(
            FadeOut(student),
            FadeOut(stop_sign),
            bottle.animate.move_to(ORIGIN + DOWN * 1.5),
            run_time=1.5
        )
        # Question mark appears
        self.play(Write(question_mark), run_time=1)
        self.wait(1)
        # Chemical formulas floating briefly to represent the unknown nature
        acid_tag = MathTex(r"H^+").set_color(RED).next_to(bottle, LEFT)
        base_tag = MathTex(r"OH^-").set_color(BLUE).next_to(bottle, RIGHT)
        self.play(FadeIn(acid_tag), FadeIn(base_tag), run_time=1)
        self.wait(2)
        # PART 3: Defining Indicators (13s - 18s)
        # Narration: "Deeni kosam manam 'Indicators' ni vadatam."
        # Clear scene for Definition
        self.play(
            FadeOut(bottle), 
            FadeOut(acid_tag), 
            FadeOut(base_tag),
            ReplacementTransform(question_mark, indicator_text),
            run_time=1.5
        )
        self.wait(1)
        # Move title up
        self.play(indicator_text.animate.to_edge(UP), run_time=1)
        # PART 4: The Mechanism/Demonstration (18s - 26.7s)
        # Narration: "Indicators ante, edaina padartham kalipinappudu tana rangu (color) marchukuni..."
        # Show Beaker setup
        self.play(
            Create(beaker_glass),
            FadeIn(liquid_rect),
            FadeIn(dropper),
            run_time=1.5
        )
        # Drop falls
        self.play(
            drop.animate.move_to(liquid_rect.get_top() + DOWN * 0.5),
            rate_func=linear,
            run_time=1
        )
        self.play(FadeOut(drop), run_time=0.2)
        # Color Change Animation (Blue -> Red/Pink)
        # Representing an indicator changing color in acid/base
        self.play(
            liquid_rect.animate.set_color(RED_E),
            run_time=2,
            rate_func=smooth
        )
        # Final descriptive text appearing below
        desc_text = Text("Color Change = Identification", font_size=32, color=YELLOW).next_to(beaker_glass, DOWN)
        self.play(Write(desc_text), run_time=1.5)
        # Hold for final narration timing
        self.wait(2.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 26.708
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
