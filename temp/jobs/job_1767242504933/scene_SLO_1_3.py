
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
        # SCENE CONFIGURATION
        # Duration: ~14.276 seconds
        # ---------------------------------------------------------
        # 1. VISUALIZATION: RAW VS RIPE MANGO (0s - 6s)
        # Narration: "Okko sari padarthala ruchi marutundi..."
        # (Sometimes taste changes. Raw mango is sour, ripe is sweet.)
        # Helper to create a mango shape geometrically
        def create_mango(color, label_tex):
            # Body of mango
            body = Ellipse(width=2.0, height=3.0, color=color, fill_opacity=0.9)
            body.rotate(PI / 6)
            # Stem
            stem = Line(start=body.get_top() + DOWN*0.2, end=body.get_top() + UP*0.3, color="#A52A2A", stroke_width=6)
            # Leaf (optional detail for realism)
            leaf = Ellipse(width=0.8, height=0.3, color=GREEN_E, fill_opacity=1)
            leaf.move_to(stem.get_end() + RIGHT*0.3 + DOWN*0.1)
            leaf.rotate(-PI/4)
            mango_group = VGroup(body, stem, leaf)
            # Label
            label = MathTex(label_tex, color=color).scale(0.8)
            label.next_to(mango_group, DOWN)
            return VGroup(mango_group, label)
        # Create Raw Mango (Green/Sour)
        raw_mango_group = create_mango(GREEN, r"\text{Sour (Pulupu)}")
        raw_mango_group.move_to(LEFT * 3.5)
        # Create Ripe Mango (Yellow/Sweet)
        ripe_mango_group = create_mango(GOLD, r"\text{Sweet (Teeyaga)}")
        ripe_mango_group.move_to(RIGHT * 3.5)
        # Arrow indicating time/change
        arrow = Arrow(start=LEFT, end=RIGHT, color=WHITE)
        arrow_label = MathTex(r"\text{Time / Ripening}").scale(0.6).next_to(arrow, UP)
        # Animation sequence for Part 1
        self.play(
            FadeIn(raw_mango_group, shift=UP),
            run_time=1.5,
            rate_func=smooth
        )
        self.wait(0.5)
        self.play(
            GrowArrow(arrow),
            Write(arrow_label),
            run_time=1.0,
            rate_func=linear
        )
        self.play(
            FadeIn(ripe_mango_group, shift=UP),
            run_time=1.5,
            rate_func=smooth
        )
        self.wait(1.5)
        # 2. TRANSITION TO COOKING (6s - 14s)
        # Narration: "Vantina taruvata kuda ruchi maruthundi."
        # (Taste also changes after cooking.)
        # Clear previous scene
        self.play(
            FadeOut(raw_mango_group),
            FadeOut(ripe_mango_group),
            FadeOut(arrow),
            FadeOut(arrow_label),
            run_time=1.0
        )
        # Construct Pot and Stove
        # Stove
        stove_base = Rectangle(width=4, height=0.5, color=GREY, fill_opacity=1)
        stove_base.move_to(DOWN * 2)
        # Fire
        fire_tris = VGroup(*[
            Triangle().scale(0.2).set_style(fill_opacity=1, fill_color=RED, stroke_width=0).rotate(PI)
            for _ in range(5)
        ])
        fire_tris.arrange(RIGHT, buff=0.1)
        fire_tris.next_to(stove_base, UP, buff=0)
        # Pot
        pot_body = Rectangle(width=3, height=2, color=BLUE_E, fill_opacity=0.8)
        pot_body.round_corners(radius=0.5)
        pot_rim = Ellipse(width=3, height=0.5, color=BLUE_D, fill_opacity=0.8)
        pot_rim.move_to(pot_body.get_top())
        pot_body.move_to(stove_base.get_top() + UP * 1.2)
        pot_rim.move_to(pot_body.get_top()) # Re-align rim
        # Vegetables inside (Circles) - Initially Green
        veg_1 = Circle(radius=0.3, color=GREEN_A, fill_opacity=1).move_to(pot_body.get_center() + DL * 0.5)
        veg_2 = Circle(radius=0.35, color=GREEN_B, fill_opacity=1).move_to(pot_body.get_center() + DR * 0.5)
        veg_3 = Circle(radius=0.25, color=GREEN_C, fill_opacity=1).move_to(pot_body.get_center() + UP * 0.3)
        vegetables = VGroup(veg_1, veg_2, veg_3)
        full_cooking_setup = VGroup(stove_base, fire_tris, pot_body, pot_rim, vegetables)
        self.play(Create(full_cooking_setup), run_time=1.5)
        # Animation: Cooking Process
        # 1. Fire flickers (simple scale transform)
        # 2. Vegetables change color (Green -> Brown/Orange)
        # 3. Steam appears
        cooked_color = ORANGE
        # Steam lines
        steam_lines = VGroup(*[
            Line(start=pot_rim.get_top() + RIGHT * (i - 1)*0.5, 
                 end=pot_rim.get_top() + UP * 1.5 + RIGHT * (i - 1)*0.5 + RIGHT*0.2, 
                 color=WHITE, stroke_opacity=0.5).add_tip(tip_length=0.1)
            for i in range(3)
        ])
        # Taste Change Icon/Text
        change_text = MathTex(r"\Delta \text{Taste}", color=YELLOW).scale(1.2)
        change_text.next_to(pot_body, UP, buff=1.5)
        # Cooking Animation
        self.play(
            # Change vegetable color
            vegetables[0].animate.set_color(cooked_color),
            vegetables[1].animate.set_color(RED_D),
            vegetables[2].animate.set_color(GOLD_E),
            # Animate steam
            Create(steam_lines),
            # Show Fire intensity (scale up slightly)
            fire_tris.animate.scale(1.2),
            run_time=2.5,
            rate_func=linear
        )
        self.play(
            Write(change_text),
            FadeOut(steam_lines, shift=UP), # Steam dissipates
            run_time=1.5
        )
        # Final hold to match duration
        self.wait(2.276)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 14.276
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
