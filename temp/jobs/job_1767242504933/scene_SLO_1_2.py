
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
                # 1. Setup Table Layout (The Student's Notebook)
        # Table frame and lines
        table_frame = Rectangle(width=12, height=6.5, color=WHITE)
        header_line = Line(start=LEFT*6 + UP*1.5, end=RIGHT*6 + UP*1.5)
        v_line1 = Line(start=LEFT*2 + UP*3.25, end=LEFT*2 + DOWN*3.25)
        v_line2 = Line(start=RIGHT*2 + UP*3.25, end=RIGHT*2 + DOWN*3.25)
        table_group = VGroup(table_frame, header_line, v_line1, v_line2)
        # Headers using Tex for LaTeX
        title = Tex(r"\textbf{Table-1}", font_size=42).move_to(UP*2.5)
        h_sour = Tex(r"\textbf{Sour (Pulupu)}", color=TEAL).move_to(LEFT*4 + UP*2)
        h_sweet = Tex(r"\textbf{Sweet (Teepi)}", color=GOLD).move_to(ORIGIN + UP*2)
        h_bitter = Tex(r"\textbf{Bitter (Chedu)}", color=MAROON).move_to(RIGHT*4 + UP*2)
        headers = VGroup(title, h_sour, h_sweet, h_bitter)
        # Animation: Draw Table and Headers
        self.play(
            Create(table_group), 
            Write(headers), 
            run_time=2, 
            rate_func=linear
        )
        # 2. Tamarind (Chintapandu) -> Sour Column
        # Representation: Irregular Maroon Shapes
        tamarind_shape = VGroup(
            Ellipse(width=0.8, height=0.5, color=MAROON, fill_opacity=1).shift(LEFT*0.2),
            Ellipse(width=0.6, height=0.4, color=MAROON, fill_opacity=1).shift(RIGHT*0.2),
        )
        tamarind_label = Tex(r"Tamarind", font_size=28).next_to(tamarind_shape, DOWN, buff=0.1)
        tamarind_icon = VGroup(tamarind_shape, tamarind_label).move_to(DOWN*2)
        # Animate Appearance
        self.play(FadeIn(tamarind_icon, shift=UP), run_time=1, rate_func=smooth)
        # Animate Flying to Sour Column
        self.play(
            tamarind_icon.animate.move_to(LEFT*4 + UP*0.5),
            run_time=2,
            rate_func=smooth
        )
        # 3. Laddu -> Sweet Column
        # Representation: Gold Circle with texture dots
        laddu_shape = Circle(radius=0.35, color=GOLD, fill_opacity=1)
        laddu_texture = VGroup(
            Dot(color=RED_B, radius=0.03).move_to(laddu_shape.get_center() + UL*0.1),
            Dot(color=RED_B, radius=0.03).move_to(laddu_shape.get_center() + DR*0.15),
            Dot(color=RED_B, radius=0.03).move_to(laddu_shape.get_center() + DL*0.05)
        )
        laddu_label = Tex(r"Laddu", font_size=28).next_to(laddu_shape, DOWN, buff=0.1)
        laddu_icon = VGroup(laddu_shape, laddu_texture, laddu_label).move_to(DOWN*2)
        # Animate Appearance
        self.play(FadeIn(laddu_icon, shift=UP), run_time=1, rate_func=smooth)
        # Animate Flying to Sweet Column
        self.play(
            laddu_icon.animate.move_to(ORIGIN + UP*0.5),
            run_time=2,
            rate_func=smooth
        )
        # 4. Bitter Gourd -> Bitter Column
        # Representation: Green bumpy Ellipse
        bg_shape = Ellipse(width=1.0, height=0.4, color=GREEN, fill_opacity=1)
        bg_bumps = VGroup(*[
            Circle(radius=0.05, color=GREEN_A, fill_opacity=1).move_to(
                bg_shape.get_center() + RIGHT*(i*0.2 - 0.4) + UP*(0.1 if i%2==0 else -0.1)
            ) for i in range(5)
        ])
        bg_label = Tex(r"Bitter Gourd", font_size=28).next_to(bg_shape, DOWN, buff=0.1)
        bg_icon = VGroup(bg_shape, bg_bumps, bg_label).move_to(DOWN*2)
        # Animate Appearance
        self.play(FadeIn(bg_icon, shift=UP), run_time=1, rate_func=smooth)
        # Animate Flying to Bitter Column
        self.play(
            bg_icon.animate.move_to(RIGHT*4 + UP*0.5),
            run_time=2,
            rate_func=smooth
        )
        # Final pause to complete the 14.852s duration
        # Current time: 2 + 1 + 2 + 1 + 2 + 1 + 2 = 11s
        # Need ~3.85s more
        self.wait(3.852)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 14.852
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
