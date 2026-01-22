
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
        # ASSET CREATION (Geometric Primitives)
        # ---------------------------------------------------------
        # 1. LEMON
        lemon_body = Ellipse(width=1.5, height=1.2, color=YELLOW, fill_opacity=0.9)
        lemon_tip_l = Arc(radius=0.2, start_angle=PI/2, angle=PI, color=YELLOW, fill_opacity=0.9).move_to(lemon_body.get_left())
        lemon_tip_r = Arc(radius=0.2, start_angle=-PI/2, angle=PI, color=YELLOW, fill_opacity=0.9).move_to(lemon_body.get_right())
        lemon_leaf = Ellipse(width=0.6, height=0.3, color=GREEN, fill_opacity=1).move_to(lemon_body.get_top()).rotate(PI/6).shift(UP*0.1)
        lemon_label = Text("Lemon", font_size=24).next_to(lemon_body, DOWN)
        lemon_group = VGroup(lemon_body, lemon_tip_l, lemon_tip_r, lemon_leaf, lemon_label)
        # 2. CURD BOWL
        bowl = Arc(radius=0.8, start_angle=PI, angle=PI, color=BLUE_D, fill_opacity=0.8)
        curd_surface = Ellipse(width=1.6, height=0.4, color=WHITE, fill_opacity=1).move_to(bowl.get_top())
        curd_label = Text("Curd", font_size=24).next_to(bowl, DOWN)
        curd_group = VGroup(bowl, curd_surface, curd_label)
        # 3. TAMARIND
        # Create a pod-like shape using multiple circles
        tam1 = Circle(radius=0.3, color=MAROON, fill_opacity=0.9)
        tam2 = Circle(radius=0.35, color=MAROON, fill_opacity=0.9).next_to(tam1, RIGHT, buff=-0.15)
        tam3 = Circle(radius=0.25, color=MAROON, fill_opacity=0.9).next_to(tam2, RIGHT, buff=-0.15).shift(UP*0.1)
        tam_stem = Line(tam1.get_left(), tam1.get_left()+LEFT*0.3, color=MAROON).set_stroke(width=4)
        tam_label = Text("Tamarind", font_size=24).next_to(tam2, DOWN).shift(DOWN*0.2)
        tamarind_group = VGroup(tam1, tam2, tam3, tam_stem, tam_label)
        # Position the food items
        food_items = VGroup(lemon_group, curd_group, tamarind_group).arrange(RIGHT, buff=1.5)
        # 4. FACE (Cartoon Student)
        face_circle = Circle(radius=1.2, color=GOLD, fill_opacity=1)
        # Normal Eyes
        eye_l_normal = Dot(color=BLACK).move_to(face_circle.get_center() + UL*0.4)
        eye_r_normal = Dot(color=BLACK).move_to(face_circle.get_center() + UR*0.4)
        eyes_normal = VGroup(eye_l_normal, eye_r_normal)
        # Sour/Squint Eyes (Lines)
        eye_l_sour = Line(start=ORIGIN, end=RIGHT*0.3, color=BLACK).move_to(eye_l_normal).rotate(PI/6)
        eye_r_sour = Line(start=ORIGIN, end=RIGHT*0.3, color=BLACK).move_to(eye_r_normal).rotate(-PI/6)
        eyes_sour = VGroup(eye_l_sour, eye_r_sour)
        # Normal Mouth
        mouth_normal = Arc(radius=0.5, start_angle=PI, angle=PI, color=BLACK).move_to(face_circle.get_center() + DOWN*0.3)
        # Puckered Mouth (Small circle)
        mouth_sour = Circle(radius=0.15, color=BLACK, fill_opacity=0.5).move_to(mouth_normal.get_top() + DOWN*0.1)
        # Face Groups
        face_normal_group = VGroup(face_circle, eyes_normal, mouth_normal)
        # Note: We will transform parts, so we don't group the sour face into one VGroup yet, 
        # but we prepare the target states.
        # 5. TEXT LABELS
        # "Sour Taste" / "Pulupu Ruchi"
        text_sour_en = Text("Sour Taste", color=YELLOW, font_size=36)
        text_sour_te = Text("(Pulupu Ruchi)", color=YELLOW, font_size=28)
        sour_label_group = VGroup(text_sour_en, text_sour_te).arrange(DOWN)
        # "Acids" / "Amlalu"
        # Using MathTex for the main term as requested by style, though it's text
        text_acid_en = MathTex(r"\textbf{ACIDS}", color=RED).scale(1.2)
        text_acid_te = Text("(Amlalu)", color=RED, font_size=32)
        acid_label_group = VGroup(text_acid_en, text_acid_te).arrange(DOWN)
        arrow = Arrow(start=LEFT, end=RIGHT, color=WHITE)
        # ---------------------------------------------------------
        # ANIMATION SEQUENCE (Total ~15s)
        # ---------------------------------------------------------
        # 1. Intro: Show Food Items (0s - 4s)
        # Narration: "Manam roju tine aaharamlo Nimmakaya, Perugu..."
        self.play(
            FadeIn(lemon_group, shift=UP),
            FadeIn(curd_group, shift=UP),
            FadeIn(tamarind_group, shift=UP),
            run_time=2,
            rate_func=smooth
        )
        self.wait(2)
        # 2. Taste Test Setup (4s - 6s)
        # Move items up to make space for the face
        self.play(
            food_items.animate.scale(0.7).to_edge(UP),
            run_time=1.5,
            rate_func=smooth
        )
        # Bring in the normal face
        face_normal_group.move_to(DOWN * 0.5)
        self.play(FadeIn(face_normal_group), run_time=0.5)
        # 3. The Reaction (6s - 9s)
        # Narration: "...pulupu ga untayi."
        # Taste reaction: Eyes squint, mouth puckers, face shakes slightly
        self.play(
            ReplacementTransform(eyes_normal, eyes_sour),
            ReplacementTransform(mouth_normal, mouth_sour),
            face_circle.animate.set_color(GREEN_B), # Face turns greenish indicating sour
            run_time=0.8,
            rate_func=linear
        )
        # Wiggle effect for sour shiver
        self.play(
            face_circle.animate.shift(RIGHT*0.1),
            rate_func=linear, run_time=0.1
        )
        self.play(
            face_circle.animate.shift(LEFT*0.2),
            rate_func=linear, run_time=0.1
        )
        self.play(
            face_circle.animate.shift(RIGHT*0.1),
            rate_func=linear, run_time=0.1
        )
        self.wait(1.9)
        # 4. Explanation (9s - 15s)
        # Narration: "Ee pulupu ruchiki karanam vatilo unde 'Acids'..."
        # Move face to left to make room for text
        face_sour_group = VGroup(face_circle, eyes_sour, mouth_sour)
        self.play(
            face_sour_group.animate.scale(0.8).to_edge(LEFT, buff=1),
            run_time=1
        )
        # Show "Sour Taste"
        sour_label_group.next_to(face_sour_group, RIGHT, buff=1)
        self.play(Write(sour_label_group), run_time=1.5)
        # Transform to "Acids"
        # Narration: "...Veetini manam Telugu lo 'Amlalu' antamu."
        arrow.next_to(sour_label_group, RIGHT)
        acid_label_group.next_to(arrow, RIGHT)
        self.play(
            GrowArrow(arrow),
            FadeIn(acid_label_group, shift=LEFT),
            run_time=2
        )
        self.wait(1.5) # Final pause to fill time
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 14.948
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
