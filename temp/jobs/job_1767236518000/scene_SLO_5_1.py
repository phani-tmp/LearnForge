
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
        # 1. The Teacher Character (Geometric Construction)
        teacher_head = Circle(radius=0.3, color=WHITE, fill_opacity=1)
        teacher_body = Line(ORIGIN, DOWN * 1.2, color=WHITE).next_to(teacher_head, DOWN, buff=0)
        # Arms
        shoulder_point = teacher_body.get_top() + DOWN * 0.1
        arm_left = Line(shoulder_point, shoulder_point + DL * 0.6, color=WHITE)
        # Right arm setup for waving (pivot at shoulder)
        arm_right_start = shoulder_point
        arm_right_end = shoulder_point + DR * 0.6
        arm_right = Line(arm_right_start, arm_right_end, color=WHITE)
        # Legs
        hip_point = teacher_body.get_bottom()
        leg_left = Line(hip_point, hip_point + DOWN * 0.8 + LEFT * 0.3, color=WHITE)
        leg_right = Line(hip_point, hip_point + DOWN * 0.8 + RIGHT * 0.3, color=WHITE)
        teacher = VGroup(teacher_head, teacher_body, arm_left, arm_right, leg_left, leg_right)
        teacher.move_to(ORIGIN)
        # 2. Acid Icon (Lemon representation)
        lemon_body = Ellipse(width=2.0, height=1.5, color=YELLOW, fill_opacity=0.8)
        lemon_tip_l = Triangle(color=YELLOW, fill_opacity=0.8).scale(0.2).rotate(90*DEGREES).next_to(lemon_body, LEFT, buff=-0.1)
        lemon_tip_r = Triangle(color=YELLOW, fill_opacity=0.8).scale(0.2).rotate(-90*DEGREES).next_to(lemon_body, RIGHT, buff=-0.1)
        acid_label = MathTex(r"\text{Acid (Lemon)}", color=YELLOW).scale(0.7)
        acid_group = VGroup(lemon_body, lemon_tip_l, lemon_tip_r)
        full_acid = VGroup(acid_group, acid_label).arrange(DOWN)
        # 3. Metal Icon (Rod representation)
        metal_rod = Rectangle(width=0.6, height=2.5, color=GREY, fill_opacity=0.9)
        # Add some shine lines
        shine_line = Line(metal_rod.get_corner(UL) + RIGHT*0.1 + DOWN*0.1, metal_rod.get_corner(DL) + RIGHT*0.1 + UP*0.1, color=WHITE, stroke_opacity=0.5)
        metal_label = MathTex(r"\text{Metal}", color=GREY).scale(0.7)
        metal_group = VGroup(metal_rod, shine_line)
        full_metal = VGroup(metal_group, metal_label).arrange(DOWN)
        # 4. Reaction Symbols
        plus_sign = MathTex(r"+").scale(1.5)
        arrow = Arrow(LEFT, RIGHT, color=WHITE)
        question_mark = MathTex(r"?").scale(2).set_color(RED)
        # 5. Telugu Text
        # Note: Rendering Telugu requires a compatible font. Using "Sans" as fallback.
        # If specific Telugu fonts are not available on the rendering system, this may show boxes.
        # However, the code logic is correct.
        telugu_text = Text("ఆమ్లాలు + లోహాలు = ?", font_size=36, color=TEAL)
        # ---------------------------------------------------------
        # ANIMATION SEQUENCE (Approx 20s)
        # ---------------------------------------------------------
        # --- Phase 1: Teacher Intro (0s - 4s) ---
        self.play(FadeIn(teacher), run_time=1.0)
        # Waving animation: Rotate arm back and forth
        self.play(
            Rotate(arm_right, angle=40*DEGREES, about_point=shoulder_point, rate_func=linear, run_time=0.5)
        )
        self.play(
            Rotate(arm_right, angle=-40*DEGREES, about_point=shoulder_point, rate_func=linear, run_time=0.5)
        )
        self.play(
            Rotate(arm_right, angle=40*DEGREES, about_point=shoulder_point, rate_func=linear, run_time=0.5)
        )
        self.play(
            Rotate(arm_right, angle=-40*DEGREES, about_point=shoulder_point, rate_func=linear, run_time=0.5)
        )
        # Move teacher to corner to make room for chemistry
        self.play(
            teacher.animate.scale(0.6).to_corner(DL),
            run_time=1.0
        )
        # --- Phase 2: Introducing Elements (4s - 12s) ---
        # Position elements
        full_acid.move_to(LEFT * 3 + UP)
        full_metal.move_to(RIGHT * 3 + UP)
        plus_sign.move_to(UP)
        # Show Acid
        self.play(
            FadeIn(acid_group, shift=UP),
            Write(acid_label),
            run_time=2.0
        )
        self.wait(0.5)
        # Show Metal
        self.play(
            FadeIn(metal_group, shift=UP),
            Write(metal_label),
            run_time=2.0
        )
        self.wait(0.5)
        # Bring them together visually
        self.play(
            full_acid.animate.move_to(LEFT * 2),
            full_metal.animate.move_to(RIGHT * 2),
            FadeIn(plus_sign),
            run_time=2.0
        )
        # --- Phase 3: The Question (12s - 16s) ---
        equation_group = VGroup(full_acid, plus_sign, full_metal)
        # Transform into a compact equation format
        target_acid = MathTex(r"\text{Acid}").move_to(LEFT * 3)
        target_plus = MathTex(r"+").next_to(target_acid, RIGHT)
        target_metal = MathTex(r"\text{Metal}").next_to(target_plus, RIGHT)
        target_arrow = MathTex(r"\rightarrow").next_to(target_metal, RIGHT)
        target_q = MathTex(r"?").next_to(target_arrow, RIGHT).set_color(RED)
        equation_visual = VGroup(target_acid, target_plus, target_metal, target_arrow, target_q)
        equation_visual.move_to(UP * 0.5)
        self.play(
            ReplacementTransform(equation_group, VGroup(target_acid, target_plus, target_metal)),
            FadeIn(target_arrow),
            FadeIn(target_q),
            run_time=3.0
        )
        # --- Phase 4: Telugu Text & Conclusion (16s - 20s) ---
        telugu_text.next_to(equation_visual, DOWN, buff=1.0)
        self.play(
            Write(telugu_text),
            run_time=2.0
        )
        # Final highlight
        box = SurroundingRectangle(equation_visual, color=BLUE, buff=0.2)
        self.play(
            Create(box),
            run_time=1.5
        )
        self.wait(0.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 20.108
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
