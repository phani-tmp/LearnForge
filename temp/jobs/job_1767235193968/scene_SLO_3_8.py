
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
                # 1. Setup Background and Title
        self.camera.background_color = "#1E1E1E" # Blackboard dark grey
        title = Text("Litmus Test Rules", font_size=40, color=GOLD)
        title.to_edge(UP)
        self.play(Write(title), run_time=1.5)
        # 2. Define The Rules (Acid, Base, Neutral)
        # Row 1: Acid
        acid_label = Text("Acid", font_size=32, color=RED).move_to(LEFT * 4 + UP * 1.5)
        acid_start = Square(side_length=0.6, color=BLUE, fill_opacity=1).next_to(acid_label, RIGHT, buff=1)
        acid_arrow = Arrow(start=LEFT, end=RIGHT, color=WHITE).next_to(acid_start, RIGHT, buff=0.5)
        acid_end = Square(side_length=0.6, color=RED, fill_opacity=1).next_to(acid_arrow, RIGHT, buff=0.5)
        acid_desc = Tex(r"Blue $\to$ Red", font_size=32).next_to(acid_end, RIGHT, buff=1)
        acid_group = VGroup(acid_label, acid_start, acid_arrow, acid_end, acid_desc)
        # Row 2: Base
        base_label = Text("Base", font_size=32, color=BLUE).move_to(LEFT * 4)
        base_start = Square(side_length=0.6, color=RED, fill_opacity=1).next_to(base_label, RIGHT, buff=1)
        base_arrow = Arrow(start=LEFT, end=RIGHT, color=WHITE).next_to(base_start, RIGHT, buff=0.5)
        base_end = Square(side_length=0.6, color=BLUE, fill_opacity=1).next_to(base_arrow, RIGHT, buff=0.5)
        base_desc = Tex(r"Red $\to$ Blue", font_size=32).next_to(base_end, RIGHT, buff=1)
        base_group = VGroup(base_label, base_start, base_arrow, base_end, base_desc)
        # Row 3: Neutral
        neutral_label = Text("Neutral", font_size=32, color=GREEN).move_to(LEFT * 4 + DOWN * 1.5)
        neutral_start = Square(side_length=0.6, color=GREY, fill_opacity=0.5).next_to(neutral_label, RIGHT, buff=0.7)
        neutral_arrow = Arrow(start=LEFT, end=RIGHT, color=WHITE).next_to(neutral_start, RIGHT, buff=0.5)
        neutral_end = Square(side_length=0.6, color=GREY, fill_opacity=0.5).next_to(neutral_arrow, RIGHT, buff=0.5)
        neutral_desc = Text("No Change", font_size=32).next_to(neutral_end, RIGHT, buff=1)
        neutral_group = VGroup(neutral_label, neutral_start, neutral_arrow, neutral_end, neutral_desc)
        # Align starts vertically
        base_start.align_to(acid_start, LEFT)
        neutral_start.align_to(acid_start, LEFT)
        # Animation Sequence for Rules
        # Acid
        self.play(FadeIn(acid_label, shift=RIGHT), run_time=0.8)
        self.play(DrawBorderThenFill(acid_start), run_time=0.5)
        self.play(Create(acid_arrow), Transform(acid_start.copy(), acid_end), Write(acid_desc), run_time=1.5)
        # Base
        self.play(FadeIn(base_label, shift=RIGHT), run_time=0.8)
        self.play(DrawBorderThenFill(base_start), run_time=0.5)
        self.play(Create(base_arrow), Transform(base_start.copy(), base_end), Write(base_desc), run_time=1.5)
        # Neutral
        self.play(FadeIn(neutral_label, shift=RIGHT), run_time=0.8)
        self.play(Create(neutral_arrow), FadeIn(neutral_desc), run_time=1.0)
        self.wait(1)
        # 3. Transition to Table 3
        # Move rules to UP left and shrink, or fade out. Let's fade out to keep it clean for the table.
        self.play(
            FadeOut(acid_group),
            FadeOut(base_group),
            FadeOut(neutral_group),
            title.animate.set_value("Table 3: Observations"),
            run_time=1.0
        )
        # 4. Draw Table 3
        # Structure: Substance | Effect | Conclusion
        table_origin = UP * 1.5
        # Horizontal Lines
        h_lines = VGroup(*[Line(LEFT*5, RIGHT*5).shift(table_origin + DOWN * i) for i in range(4)])
        # Vertical Lines
        v_lines = VGroup(
            Line(table_origin, table_origin + DOWN*3), # Left
            Line(table_origin + RIGHT*3.33 - LEFT*5, table_origin + RIGHT*3.33 - LEFT*5 + DOWN*3).shift(LEFT*5), # Div 1
            Line(table_origin + RIGHT*6.66 - LEFT*5, table_origin + RIGHT*6.66 - LEFT*5 + DOWN*3).shift(LEFT*5), # Div 2
            Line(table_origin + RIGHT*10 - LEFT*5, table_origin + RIGHT*10 - LEFT*5 + DOWN*3).shift(LEFT*5) # Right
        )
        # Headers
        headers = VGroup(
            Text("Substance", font_size=24).move_to(table_origin + DOWN*0.5 + LEFT*3.5),
            Text("Color Change", font_size=24).move_to(table_origin + DOWN*0.5),
            Text("Type", font_size=24).move_to(table_origin + DOWN*0.5 + RIGHT*3.5)
        )
        table_structure = VGroup(h_lines, v_lines, headers)
        self.play(Create(table_structure), run_time=1.5)
        # Row 1 Data: Lemon Juice
        r1_sub = Text("Lemon Juice", font_size=24, color=YELLOW).move_to(table_origin + DOWN*1.5 + LEFT*3.5)
        r1_chg = Tex(r"Blue $\to$ Red", font_size=24, color=RED).move_to(table_origin + DOWN*1.5)
        r1_typ = Text("Acid", font_size=24, color=RED).move_to(table_origin + DOWN*1.5 + RIGHT*3.5)
        # Row 2 Data: Soap Water
        r2_sub = Text("Soap Water", font_size=24, color=WHITE).move_to(table_origin + DOWN*2.5 + LEFT*3.5)
        r2_chg = Tex(r"Red $\to$ Blue", font_size=24, color=BLUE).move_to(table_origin + DOWN*2.5)
        r2_typ = Text("Base", font_size=24, color=BLUE).move_to(table_origin + DOWN*2.5 + RIGHT*3.5)
        # Animate Filling
        self.play(Write(r1_sub), run_time=0.5)
        self.play(FadeIn(r1_chg, shift=UP), run_time=0.5)
        # Checkmark effect for conclusion
        check1 = MathTex(r"\checkmark").scale(1.5).set_color(GREEN).move_to(r1_typ.get_center())
        self.play(Transform(check1, r1_typ), run_time=0.8)
        self.play(Write(r2_sub), run_time=0.5)
        self.play(FadeIn(r2_chg, shift=UP), run_time=0.5)
        check2 = MathTex(r"\checkmark").scale(1.5).set_color(GREEN).move_to(r2_typ.get_center())
        self.play(Transform(check2, r2_typ), run_time=0.8)
        # 5. Final Pause to hit ~19.58s
        # Current roughly: 1.5 + 0.8+0.5+1.5 (2.8) + 2.8 + 1.8 + 1.0 (trans) + 1.5 (table) + 1.8 (fill1) + 1.8 (fill2) = ~16.5s
        # Need ~3s more
        final_text = Text("Fill Table-3 in your book!", font_size=36, color=YELLOW).next_to(table_structure, DOWN, buff=0.5)
        self.play(Write(final_text), run_time=1.5)
        self.wait(2)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 19.58
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
