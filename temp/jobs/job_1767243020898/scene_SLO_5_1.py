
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
                # 1. Setup Stage & Assets
        # Title Text - English and Telugu
        # Note: Using Text for multilingual support. 
        title_en = Text("Acids reacting with Metals", font_size=36, color=BLUE).to_edge(UP)
        title_te = Text("ఆమ్లాలు - లోహాలు", font_size=32, color=TEAL).next_to(title_en, DOWN, buff=0.2)
        titles = VGroup(title_en, title_te)
        # Lab Table
        table_line = Line(start=LEFT * 7, end=RIGHT * 7, color=WHITE, stroke_width=4).shift(DOWN * 2.5)
        # 2. Character: 7th Grade Student (Geometric representation)
        head = Circle(radius=0.5, color=WHITE, fill_opacity=0).shift(LEFT * 4 + UP * 0.5)
        body = Line(head.get_bottom(), head.get_bottom() + DOWN * 1.5, color=WHITE)
        arms = Line(LEFT * 0.5, RIGHT * 0.5).move_to(body.get_center() + UP * 0.3)
        smile = Arc(radius=0.3, start_angle=200 * DEGREES, angle=140 * DEGREES, color=WHITE).move_to(head.get_center() + UP * 0.1)
        # Eyes
        eye_l = Dot(point=head.get_center() + UL * 0.15 + RIGHT * 0.05, radius=0.05)
        eye_r = Dot(point=head.get_center() + UR * 0.15 + LEFT * 0.05, radius=0.05)
        student = VGroup(head, body, arms, smile, eye_l, eye_r)
        # 3. Lab Equipment: Test Tubes
        def create_test_tube(position):
            # Glass tube
            tube_outline = VGroup(
                Line(UP, DOWN, color=WHITE),
                Arc(radius=0.3, start_angle=PI, angle=-PI, color=WHITE),
                Line(DOWN + RIGHT*0.6, UP + RIGHT*0.6, color=WHITE)
            ).set_stroke(width=2)
            # Liquid (Lemon Juice / Acid)
            liquid = Rectangle(width=0.6, height=1.0, color=YELLOW, fill_opacity=0.6, stroke_width=0)
            liquid_bottom = Arc(radius=0.3, start_angle=PI, angle=-PI, color=YELLOW, fill_opacity=0.6, stroke_width=0)
            liquid_group = VGroup(liquid, liquid_bottom).arrange(DOWN, buff=0)
            liquid_group.move_to(tube_outline.get_bottom() + UP * 0.3 + RIGHT * 0.3)
            full_tube = VGroup(liquid_group, tube_outline).move_to(position)
            return full_tube, liquid_group
        # Create two tubes
        tube_1_pos = LEFT * 1 + DOWN * 1.2
        tube_2_pos = RIGHT * 2 + DOWN * 1.2
        tube_zn, liquid_zn = create_test_tube(tube_1_pos)
        tube_mg, liquid_mg = create_test_tube(tube_2_pos)
        # Labels for tubes
        label_lemon = Text("Lemon Juice (Acid)", font_size=20, color=YELLOW).next_to(VGroup(tube_zn, tube_mg), UP, buff=0.5)
        # 4. Metals (Zinc and Magnesium)
        # Zinc: Small grey polygons
        zinc_pieces = VGroup(*[
            RegularPolygon(n=6, radius=0.1, color=GREY, fill_opacity=1).shift(
                tube_1_pos + LEFT * 1.5 + np.array([np.random.uniform(-0.3, 0.3), np.random.uniform(-0.2, 0.2), 0])
            ) for _ in range(3)
        ])
        label_zn = MathTex(r"Zn").next_to(zinc_pieces, UP, buff=0.1).scale(0.8)
        zinc_group = VGroup(zinc_pieces, label_zn)
        # Magnesium: Small silver strips (Rectangles)
        magnesium_pieces = VGroup(*[
            Rectangle(width=0.4, height=0.1, color=LIGHT_GREY, fill_opacity=1).rotate(angle=np.random.uniform(0, PI)).shift(
                tube_2_pos + RIGHT * 1.5 + np.array([np.random.uniform(-0.3, 0.3), np.random.uniform(-0.2, 0.2), 0])
            ) for _ in range(3)
        ])
        label_mg = MathTex(r"Mg").next_to(magnesium_pieces, UP, buff=0.1).scale(0.8)
        magnesium_group = VGroup(magnesium_pieces, label_mg)
        # ---------------- ANIMATION SEQUENCE (Total ~10.8s) ----------------
        # 0s - 2.5s: Intro Scene
        self.play(
            FadeIn(titles, shift=DOWN),
            Create(table_line),
            FadeIn(student, shift=RIGHT),
            run_time=2.5,
            rate_func=smooth
        )
        # 2.5s - 6s: Create Tubes and Fill Acid
        self.play(
            Create(tube_zn),
            Create(tube_mg),
            run_time=1.5,
            rate_func=smooth
        )
        self.play(
            FadeIn(liquid_zn, shift=UP),
            FadeIn(liquid_mg, shift=UP),
            Write(label_lemon),
            run_time=2.0,
            rate_func=linear
        )
        # 6s - 10.8s: Introduce Metals and Pondering
        self.play(
            FadeIn(zinc_group, shift=RIGHT),
            FadeIn(magnesium_group, shift=LEFT),
            run_time=2.0,
            rate_func=smooth
        )
        # Student looks at the experiment (simple thought bubble logic or gesture)
        thought_bubble = MathTex(r"Acid + Metal \rightarrow ?").scale(0.7)
        thought_bubble.next_to(student, UP + RIGHT, buff=0.1)
        self.play(
            Write(thought_bubble),
            student.animate.shift(RIGHT * 0.2), # Slight movement to show engagement
            run_time=2.8,
            rate_func=smooth
        )
        self.wait(0.044) # Pad to exact timing
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 10.844
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
