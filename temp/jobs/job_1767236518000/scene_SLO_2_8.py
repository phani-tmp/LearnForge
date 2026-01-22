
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
        # SEGMENT 1: MONTAGE OF EXPERIMENTS (0s - 6s)
        # ---------------------------------------------------------
        # 1. Turmeric Paper Visualization
        # A yellow paper with a red design (drawing)
        paper = Rectangle(height=4, width=3, color=YELLOW, fill_color=YELLOW, fill_opacity=0.8)
        # Simple flower drawing pattern
        drawing_center = Dot(color=RED, radius=0.2)
        petals = VGroup(*[
            Ellipse(width=0.5, height=1.2, color=RED, fill_color=RED, fill_opacity=0.9)
            .move_to(drawing_center)
            .shift(0.8 * np.array([np.cos(angle), np.sin(angle), 0]))
            .rotate(angle - PI/2)
            for angle in np.linspace(0, 2*PI, 6, endpoint=False)
        ])
        turmeric_art = VGroup(paper, petals, drawing_center)
        turmeric_label = Text("Turmeric Art", font_size=24, color=BLACK).next_to(paper, DOWN, buff=0.2)
        turmeric_group = VGroup(turmeric_art, turmeric_label).to_edge(LEFT, buff=1.5)
        # 2. Hibiscus Indicators (Beakers)
        # Beaker shape
        def create_beaker(color, label_text):
            beaker_outline = VGroup(
                Line(UL, DL), Line(DL, DR), Line(DR, UR)
            ).set_stroke(width=4, color=WHITE).scale(0.8)
            liquid = Rectangle(height=1.2, width=1.4, fill_color=color, fill_opacity=0.6, stroke_width=0)
            liquid.move_to(beaker_outline.get_bottom() + UP*0.65)
            label = Text(label_text, font_size=20).next_to(beaker_outline, DOWN)
            return VGroup(beaker_outline, liquid, label)
        # Acid (Pink/Magenta) and Base (Green)
        beaker_acid = create_beaker(color=MAROON, label_text="Acid") # Hibiscus turns dark pink/magenta in acid
        beaker_base = create_beaker(color=GREEN, label_text="Base")  # Hibiscus turns green in base
        hibiscus_group = VGroup(beaker_acid, beaker_base).arrange(RIGHT, buff=1.0)
        hibiscus_group.to_edge(RIGHT, buff=1.5)
        # Animation: Fade in the montage
        self.play(
            FadeIn(turmeric_group, shift=UP),
            FadeIn(hibiscus_group, shift=UP),
            run_time=2,
            rate_func=smooth
        )
        # Slight emphasis animation
        self.play(
            turmeric_group.animate.scale(1.05),
            hibiscus_group.animate.scale(1.05),
            run_time=2, 
            rate_func=linear
        )
        self.play(
            turmeric_group.animate.scale(1/1.05),
            hibiscus_group.animate.scale(1/1.05),
            run_time=1,
            rate_func=linear
        )
        self.wait(1)
        # ---------------------------------------------------------
        # SEGMENT 2: OBSERVATION TABLE (6s - 13s)
        # ---------------------------------------------------------
        # Create Table Structure
        # Using geometric lines instead of MobjectTable for strict shape control
        header_line = Line(LEFT*3, RIGHT*3, color=WHITE)
        vertical_line = Line(UP*1.5, DOWN*1.5, color=WHITE)
        border_rect = Rectangle(width=6.5, height=3.5, color=BLUE)
        # Text Content
        title = Text("Table 2: Observations", font_size=32, color=YELLOW).next_to(border_rect, UP)
        h1 = Text("Substance", font_size=24).move_to(UP*1 + LEFT*1.5)
        h2 = Text("Color Change", font_size=24).move_to(UP*1 + RIGHT*1.5)
        row1_left = Text("Lemon Juice", font_size=24, color=WHITE).move_to(UP*0.2 + LEFT*1.5)
        row1_right = Text("Magenta", font_size=24, color=MAROON).move_to(UP*0.2 + RIGHT*1.5)
        row2_left = Text("Soap Water", font_size=24, color=WHITE).move_to(DOWN*0.6 + LEFT*1.5)
        row2_right = Text("Green", font_size=24, color=GREEN).move_to(DOWN*0.6 + RIGHT*1.5)
        table_group = VGroup(
            border_rect, header_line, vertical_line,
            h1, h2, row1_left, row1_right, row2_left, row2_right
        ).ORIGIN()
        # Transition: Montage transforms into Table
        self.play(
            ReplacementTransform(VGroup(turmeric_group, hibiscus_group), table_group),
            Write(title),
            run_time=2,
            rate_func=smooth
        )
        # Simulate checking off or highlighting entries
        check1 = MathTex(r"\checkmark", color=GREEN).next_to(row1_right, RIGHT)
        check2 = MathTex(r"\checkmark", color=GREEN).next_to(row2_right, RIGHT)
        self.play(FadeIn(check1, scale=0.5), run_time=0.8)
        self.play(FadeIn(check2, scale=0.5), run_time=0.8)
        self.wait(2)
        # ---------------------------------------------------------
        # SEGMENT 3: CONCLUSION & TEXT (13s - 18.88s)
        # ---------------------------------------------------------
        # Clear screen
        self.play(
            FadeOut(table_group),
            FadeOut(title),
            FadeOut(check1),
            FadeOut(check2),
            run_time=1
        )
        # Final Text
        # Note: Using standard Text for Telugu. Ensure font support or it may render boxes.
        # If specific font is needed, add font="FontName" argument.
        fun_text = Text("Science is Fun!", font_size=48, color=TEAL)
        telugu_text = Text("ప్రయత్నించండి", font_size=40, color=GOLD) # 'Try it yourself'
        final_group = VGroup(fun_text, telugu_text).arrange(DOWN, buff=0.5)
        # Decorative particles (Circles)
        particles = VGroup(*[
            Circle(radius=0.1, color=random_color(), fill_opacity=0.8)
            .move_to(np.array([np.random.uniform(-4, 4), np.random.uniform(-3, 3), 0]))
            for _ in range(15)
        ])
        self.play(
            Write(final_group),
            FadeIn(particles, lag_ratio=0.1),
            run_time=2,
            rate_func=smooth
        )
        # Gentle floating for particles
        self.play(
            particles.animate.shift(UP*0.5).set_opacity(0),
            run_time=2.5,
            rate_func=linear
        )
        # Final Fade Out
        self.play(FadeOut(final_group), run_time=0.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 18.884
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
