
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
                # Scene 8: The Process of Neutralization
        # Narration: "What happens when an acid and a base mix? We call this 'Neutralization'. 
        # Let's learn this process from the 7th grade science lesson through an experiment."
        # 1. Setup Title
        # Note: For Telugu text, ensure a font like 'Nirmala UI', 'Arial Unicode MS', or 'Tiro Telugu' is installed.
        # Using 'Arial' as a generic fallback which often covers basic unicode.
        title_text = Text("Neutralization / తటస్థీకరణ", font_size=36, color=YELLOW, font="Arial")
        title_text.to_edge(UP)
        # 2. Create Lab Bench (Stylized)
        bench = Line(start=LEFT * 7, end=RIGHT * 7, color=GREY, stroke_width=5)
        bench.shift(DOWN * 2)
        # 3. Create Acid Bottle (Left Side)
        # Glass shape
        acid_beaker_glass = VGroup(
            Line(LEFT * 0.7 + UP * 1, LEFT * 0.7 + DOWN * 0.8), # Left wall
            Arc(radius=0.7, start_angle=PI, angle=PI).shift(UP * 0.2 + DOWN * 1), # Bottom arc
            Line(RIGHT * 0.7 + DOWN * 0.8, RIGHT * 0.7 + UP * 1) # Right wall
        )
        acid_beaker_glass.set_color(WHITE)
        acid_beaker_glass.set_stroke(width=4)
        # Liquid
        acid_liquid = VGroup(
            Line(LEFT * 0.65 + DOWN * 0.8, LEFT * 0.65 + UP * 0.2),
            Line(RIGHT * 0.65 + DOWN * 0.8, RIGHT * 0.65 + UP * 0.2),
            Arc(radius=0.65, start_angle=PI, angle=PI).shift(UP * 0.2 + DOWN * 1),
            Line(LEFT * 0.65 + UP * 0.2, RIGHT * 0.65 + UP * 0.2) # Top surface
        )
        acid_liquid.set_fill(RED, opacity=0.6)
        acid_liquid.set_stroke(width=0)
        acid_label = Text("Acid", font_size=24, color=RED).next_to(acid_beaker_glass, UP)
        acid_group = VGroup(acid_beaker_glass, acid_liquid, acid_label)
        acid_group.move_to(LEFT * 3.5 + DOWN * 0.5)
        # 4. Create Base Bottle (Right Side)
        # Copying geometry for consistency
        base_beaker_glass = acid_beaker_glass.copy()
        base_liquid = acid_liquid.copy()
        base_liquid.set_fill(BLUE, opacity=0.6)
        base_label = Text("Base", font_size=24, color=BLUE).next_to(base_beaker_glass, UP)
        base_group = VGroup(base_beaker_glass, base_liquid, base_label)
        base_group.move_to(RIGHT * 3.5 + DOWN * 0.5)
        # 5. Arrows and Question Mark
        arrow_left = Arrow(start=acid_group.get_right(), end=ORIGIN + LEFT*0.5, color=WHITE, buff=0.2)
        arrow_right = Arrow(start=base_group.get_left(), end=ORIGIN + RIGHT*0.5, color=WHITE, buff=0.2)
        question_mark = Text("?", font_size=96, color=GOLD)
        question_mark.move_to(ORIGIN + UP * 0.5)
        # 6. Symbolic Equation (Using MathTex as required)
        equation = MathTex(r"\text{Acid} + \text{Base} \rightarrow \text{Salt} + \text{Water} + \text{Heat}")
        equation.scale(0.8)
        equation.next_to(question_mark, DOWN, buff=1.5)
        equation.set_opacity(0) # Hidden initially
        # --- ANIMATION SEQUENCE (Total approx 14.5s) ---
        # 0s - 2s: Title and Bench
        self.play(Write(title_text), run_time=1.5, rate_func=smooth)
        self.play(Create(bench), run_time=0.5, rate_func=linear)
        # 2s - 5s: Bottles appear
        self.play(
            FadeIn(acid_group, shift=DOWN),
            FadeIn(base_group, shift=DOWN),
            run_time=2.0,
            rate_func=smooth
        )
        self.wait(1)
        # 5s - 9s: Mixing concept
        self.play(
            GrowArrow(arrow_left),
            GrowArrow(arrow_right),
            run_time=1.5,
            rate_func=smooth
        )
        self.play(
            Write(question_mark),
            run_time=1.5,
            rate_func=linear
        )
        self.wait(1)
        # 9s - 12s: Emphasize the reaction/question
        self.play(
            Indicate(question_mark, color=TEAL, scale_factor=1.2),
            run_time=1.5
        )
        # Hint at the result (fade in equation slightly or just hold mystery)
        # We will show the equation as a teaser for the next part
        self.play(
            question_mark.animate.shift(UP * 0.5),
            FadeIn(equation, shift=UP),
            run_time=1.5,
            rate_func=smooth
        )
        # 12s - 14.5s: Hold
        self.wait(2.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 14.564
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
