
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
                # --- SCENE SETUP ---
        # Timing goal: ~19 seconds
        # 1. LAB SETUP (BEAKER)
        # Create a U-shaped beaker using lines
        beaker_bottom = Line(DL, DR).set_stroke(width=4)
        beaker_left = Line(DL, UL).set_stroke(width=4)
        beaker_right = Line(DR, UR).set_stroke(width=4)
        beaker = VGroup(beaker_bottom, beaker_left, beaker_right).scale(1.2).shift(DOWN * 1.5)
        self.play(Create(beaker), run_time=1.5, rate_func=smooth)
        # 2. ACID POURING (HCl)
        # Test tube representation
        acid_tube = RoundedRectangle(corner_radius=0.2, height=1.5, width=0.4).set_fill(RED, opacity=0.5).set_stroke(WHITE, 2)
        acid_label = Text("Acid (HCl)", font_size=24, color=RED).next_to(acid_tube, UP)
        acid_group = VGroup(acid_tube, acid_label).move_to(UP + LEFT * 2)
        self.play(FadeIn(acid_group), run_time=1)
        # Pouring animation
        # Rotate tube
        self.play(Rotate(acid_group, angle=-PI/3), run_time=1)
        # Liquid stream
        stream_start = acid_tube.get_corner(DR) + LEFT * 0.1 # approximate spout
        stream_end = beaker.get_bottom() + UP * 0.2
        acid_stream = Line(stream_start, stream_end, stroke_width=4, color=RED)
        # Liquid filling the beaker
        beaker_liquid = Rectangle(width=beaker_bottom.get_length() - 0.1, height=1.5)
        beaker_liquid.set_fill(RED, opacity=0.6).set_stroke(width=0)
        beaker_liquid.move_to(beaker_bottom.get_center(), aligned_edge=DOWN)
        self.play(Create(acid_stream), run_time=0.5)
        self.play(
            GrowFromEdge(beaker_liquid, DOWN), 
            run_time=2, 
            rate_func=linear
        )
        self.play(FadeOut(acid_stream), FadeOut(acid_group), run_time=1)
        # 3. BASE ADDITION (NaOH)
        # Base test tube
        base_tube = RoundedRectangle(corner_radius=0.2, height=1.5, width=0.4).set_fill(BLUE, opacity=0.5).set_stroke(WHITE, 2)
        base_label = Text("Base (NaOH)", font_size=24, color=BLUE).next_to(base_tube, UP)
        base_group = VGroup(base_tube, base_label).move_to(UP + RIGHT * 0.5) # Position above beaker
        self.play(FadeIn(base_group), run_time=1)
        # Droplet animation
        drops = VGroup()
        for i in range(3):
            drop = Circle(radius=0.08, color=BLUE, fill_opacity=1).move_to(base_tube.get_bottom())
            target = beaker_liquid.get_top() + DOWN * 0.5
            # Animate drop falling and fading into liquid
            self.play(
                MoveAlongPath(drop, Line(base_tube.get_bottom(), target)),
                run_time=0.6,
                rate_func=linear
            )
            # Flash liquid color slightly to show reaction step
            if i < 2:
                self.play(beaker_liquid.animate.set_color(interpolate_color(RED, PURPLE, (i+1)/3)), run_time=0.2)
            else:
                # Final neutralization color (Greenish/Teal for visual contrast of 'Neutral')
                self.play(beaker_liquid.animate.set_color(TEAL), run_time=0.5)
        self.play(FadeOut(base_group), run_time=1)
        # 4. SALT CRYSTALS FORMATION
        # Create small squares at the bottom
        crystals = VGroup()
        for i in range(10):
            s = Square(side_length=0.15).set_fill(WHITE, opacity=0.8).set_stroke(width=0)
            # Random positioning at bottom of beaker
            x_pos = random.uniform(-1, 1)
            y_pos = random.uniform(0, 0.5)
            s.move_to(beaker_bottom.get_center() + RIGHT * x_pos + UP * y_pos)
            crystals.add(s)
        salt_label = Text("Salt (NaCl)", font_size=24, color=WHITE).next_to(beaker, RIGHT)
        arrow = Arrow(salt_label.get_left(), crystals.get_center(), buff=0.1)
        self.play(
            FadeIn(crystals, lag_ratio=0.1),
            Write(salt_label),
            Create(arrow),
            run_time=2
        )
        # 5. EQUATION & TITLE
        # Chemical Equation
        equation = MathTex(
            r"HCl", r" + ", r"NaOH", r" \rightarrow ", r"NaCl", r" + ", r"H_2O"
        )
        # Color coding parts
        equation[0].set_color(RED)   # HCl
        equation[2].set_color(BLUE)  # NaOH
        equation[4].set_color(TEAL)  # NaCl
        equation.move_to(UP * 2.5)
        # Title Text (English + Telugu)
        # Note: Telugu rendering depends on system fonts. 
        # Using standard Text object which attempts to render generic sans-serif.
        title_text = Text("Neutralization / తటస్థీకరణ", font_size=36, color=YELLOW)
        title_text.next_to(equation, DOWN)
        self.play(Write(equation), run_time=2)
        self.play(FadeIn(title_text, shift=UP), run_time=1.5)
        # 6. FINAL HOLD
        self.wait(2)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 19.052
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
