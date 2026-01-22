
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
                # Scene 4: Neutralization, Salts, and Acid Rain - Part 1
                # 1. Setup Objects
                # Create Acid Beaker (Left)
                acid_glass = VGroup(
                    Line(UL, DL), Line(DL, DR), Line(DR, UR)
                ).set_stroke(WHITE, 4).set_width(1.5).set_height(2)
                acid_liquid = Rectangle(width=1.3, height=1.5).set_stroke(width=0).set_fill(RED, opacity=0.6)
                acid_liquid.align_to(acid_glass.get_bottom(), DOWN).shift(UP*0.1)
                acid_label = Text("Acid", font_size=24, color=RED).next_to(acid_glass, UP)
                acid_group = VGroup(acid_glass, acid_liquid, acid_label).move_to(LEFT * 3 + UP * 1)
                # Create Base Beaker (Right)
                base_glass = acid_glass.copy()
                base_liquid = acid_liquid.copy().set_fill(BLUE, opacity=0.6)
                base_label = Text("Base", font_size=24, color=BLUE).next_to(base_glass, UP)
                base_group = VGroup(base_glass, base_liquid, base_label).move_to(RIGHT * 3 + UP * 1)
                # Create Mixing Beaker (Center Bottom)
                mix_glass = acid_glass.copy().set_width(2.5).set_height(2.5)
                mix_glass.move_to(DOWN * 1.5)
                mix_liquid = Rectangle(width=2.3, height=2.0).set_stroke(width=0).set_fill(GREEN, opacity=0.6)
                mix_liquid.align_to(mix_glass.get_bottom(), DOWN).shift(UP*0.1)
                mix_liquid_target_height = mix_liquid.height
                mix_liquid.stretch_to_fit_height(0.01).align_to(mix_glass.get_bottom(), DOWN).shift(UP*0.1) # Start empty
                # 2. Animation Phase 1: Intro (0s - 3s)
                self.play(
                    FadeIn(acid_group, shift=DOWN),
                    FadeIn(base_group, shift=DOWN),
                    Create(mix_glass),
                    run_time=2,
                    rate_func=smooth
                )
                self.wait(1)
                # 3. Animation Phase 2: Pouring (3s - 7s)
                # Tilt beakers
                self.play(
                    Rotate(acid_group, -30 * DEGREES, about_point=acid_group.get_center()),
                    Rotate(base_group, 30 * DEGREES, about_point=base_group.get_center()),
                    run_time=1,
                    rate_func=smooth
                )
                # Create streams
                stream_left = Line(
                    acid_glass.get_corner(UR) + LEFT*0.2, 
                    mix_glass.get_bottom() + LEFT*0.5, 
                    color=RED, stroke_width=4
                ).set_opacity(0.6)
                stream_right = Line(
                    base_glass.get_corner(UL) + RIGHT*0.2, 
                    mix_glass.get_bottom() + RIGHT*0.5, 
                    color=BLUE, stroke_width=4
                ).set_opacity(0.6)
                self.play(
                    Create(stream_left),
                    Create(stream_right),
                    run_time=0.5
                )
                # Empty top, fill bottom
                self.play(
                    acid_liquid.animate.stretch_to_fit_height(0.1).align_to(acid_glass.get_bottom(), DL).shift(UP*0.1 + RIGHT*0.1),
                    base_liquid.animate.stretch_to_fit_height(0.1).align_to(base_glass.get_bottom(), DR).shift(UP*0.1 + LEFT*0.1),
                    mix_liquid.animate.stretch_to_fit_height(mix_liquid_target_height).align_to(mix_glass.get_bottom(), DOWN).shift(UP*0.1),
                    run_time=2.5,
                    rate_func=linear
                )
                # Remove streams and reset rotation
                self.play(
                    FadeOut(stream_left),
                    FadeOut(stream_right),
                    Rotate(acid_group, 30 * DEGREES, about_point=acid_group.get_center()),
                    Rotate(base_group, -30 * DEGREES, about_point=base_group.get_center()),
                    run_time=1
                )
                # 4. Animation Phase 3: Neutralization & Sparkles (7s - 10s)
                # Create sparkles (random small stars/circles)
                sparkles = VGroup()
                for _ in range(10):
                    s = Star(n=4, outer_radius=0.15, inner_radius=0.05, color=YELLOW, fill_opacity=1)
                    s.move_to(mix_liquid.get_center() + np.array([np.random.uniform(-0.8, 0.8), np.random.uniform(-0.5, 0.5), 0]))
                    sparkles.add(s)
                # Flash liquid color and show sparkles
                self.play(
                    mix_liquid.animate.set_color(TEAL), # Neutral color
                    LaggedStart(*[
                        Succession(FadeIn(s, scale=0.5), FadeOut(s, scale=1.5))
                        for s in sparkles
                    ], lag_ratio=0.1),
                    run_time=2
                )
                self.wait(1)
                # 5. Animation Phase 4: Equation (10s - 16.7s)
                # MathTex Equation: HCl + NaOH -> NaCl + H2O
                eq_part1 = MathTex(r"HCl", color=RED).scale(1.2)
                eq_plus1 = MathTex(r"+").scale(1.2)
                eq_part2 = MathTex(r"NaOH", color=BLUE).scale(1.2)
                eq_arrow = MathTex(r"\rightarrow").scale(1.2)
                eq_salt = MathTex(r"NaCl", color=TEAL).scale(1.2)
                eq_plus2 = MathTex(r"+").scale(1.2)
                eq_water = MathTex(r"H_2O", color=WHITE).scale(1.2)
                equation_group = VGroup(eq_part1, eq_plus1, eq_part2, eq_arrow, eq_salt, eq_plus2, eq_water)
                equation_group.arrange(RIGHT, buff=0.2).to_edge(UP, buff=1)
                # General Text
                text_label = Text("Acid + Base = Salt", font_size=36).next_to(equation_group, DOWN, buff=0.5)
                self.play(
                    Write(equation_group),
                    run_time=3,
                    rate_func=smooth
                )
                self.play(FadeIn(text_label, shift=UP), run_time=1)
                # Highlight Salt
                box = SurroundingRectangle(eq_salt, color=YELLOW, buff=0.1)
                self.play(Create(box), run_time=1)
                self.wait(2.7) # Pad to reach ~16.77s
        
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
