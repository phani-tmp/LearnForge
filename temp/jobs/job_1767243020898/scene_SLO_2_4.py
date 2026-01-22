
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
                # Scene 2: The Litmus Test: Defining Acids and Bases (Blue and Red Litmus) - Part 4
        # Narration: "Gurtupettukondi pillalu: Blue nundi Red aithe Acid. Red nundi Blue aithe Base. Ee change lekapothe avi Neutral substances."
        # 1. SETUP CONTAINERS
        # Left Side: Acid
        acid_beaker = VGroup(
            Line(UL, DL), Line(DL, DR), Line(DR, UR)
        ).set_stroke(WHITE, 4).scale(0.8).move_to(LEFT * 4)
        acid_liquid = Rectangle(width=1.6, height=1.0).set_fill(TEAL, 0.5).set_stroke(width=0)
        acid_liquid.move_to(acid_beaker.get_bottom() + UP * 0.5)
        acid_label = MathTex(r"\text{ACID}").scale(0.8).next_to(acid_beaker, DOWN)
        # Right Side: Base
        base_beaker = acid_beaker.copy().move_to(RIGHT * 4)
        base_liquid = acid_liquid.copy().set_fill(YELLOW, 0.5).move_to(base_beaker.get_bottom() + UP * 0.5)
        base_label = MathTex(r"\text{BASE}").scale(0.8).next_to(base_beaker, DOWN)
        # Center: Neutral
        neutral_beaker = acid_beaker.copy().move_to(DOWN * 1.5)
        neutral_liquid = acid_liquid.copy().set_fill(BLUE_A, 0.3).move_to(neutral_beaker.get_bottom() + UP * 0.5)
        neutral_label = MathTex(r"\text{NEUTRAL}").scale(0.8).next_to(neutral_beaker, DOWN)
        # Grouping setups
        acid_group = VGroup(acid_beaker, acid_liquid, acid_label)
        base_group = VGroup(base_beaker, base_liquid, base_label)
        neutral_group = VGroup(neutral_beaker, neutral_liquid, neutral_label)
        # 2. SETUP LITMUS STRIPS
        # Strips are composed of top and bottom halves to animate the color change of the dipped part only
        # Acid Strip (Starts Blue)
        acid_strip_top = Rectangle(width=0.4, height=1.0).set_fill(BLUE, 1).set_stroke(WHITE, 1)
        acid_strip_bottom = Rectangle(width=0.4, height=1.0).set_fill(BLUE, 1).set_stroke(WHITE, 1)
        acid_strip = VGroup(acid_strip_top, acid_strip_bottom).arrange(DOWN, buff=0).next_to(acid_beaker, UP, buff=0.5)
        # Base Strip (Starts Red)
        base_strip_top = Rectangle(width=0.4, height=1.0).set_fill(RED, 1).set_stroke(WHITE, 1)
        base_strip_bottom = Rectangle(width=0.4, height=1.0).set_fill(RED, 1).set_stroke(WHITE, 1)
        base_strip = VGroup(base_strip_top, base_strip_bottom).arrange(DOWN, buff=0).next_to(base_beaker, UP, buff=0.5)
        # Neutral Strip (Starts Purple/Grey)
        neutral_strip_top = Rectangle(width=0.4, height=1.0).set_fill(PURPLE, 1).set_stroke(WHITE, 1)
        neutral_strip_bottom = Rectangle(width=0.4, height=1.0).set_fill(PURPLE, 1).set_stroke(WHITE, 1)
        neutral_strip = VGroup(neutral_strip_top, neutral_strip_bottom).arrange(DOWN, buff=0).next_to(neutral_beaker, UP, buff=0.5)
        # 3. RULE TEXT
        rule_acid = MathTex(r"\text{Blue } \to \text{ Red}").scale(0.7).next_to(acid_beaker, UP, buff=2.5)
        rule_base = MathTex(r"\text{Red } \to \text{ Blue}").scale(0.7).next_to(base_beaker, UP, buff=2.5)
        rule_neutral = MathTex(r"\text{No Change}").scale(0.7).next_to(neutral_beaker, UP, buff=2.5)
        # 4. ANIMATION SEQUENCE (Total ~10.4s)
        # Step 1: Fade In Setup (2s)
        self.play(
            FadeIn(acid_group),
            FadeIn(base_group),
            FadeIn(neutral_group),
            FadeIn(acid_strip),
            FadeIn(base_strip),
            FadeIn(neutral_strip),
            run_time=2.0,
            rate_func=smooth
        )
        # Step 2: Dip Strips (2s)
        # Move strips down so bottom half is in liquid
        self.play(
            acid_strip.animate.shift(DOWN * 1.5),
            base_strip.animate.shift(DOWN * 1.5),
            neutral_strip.animate.shift(DOWN * 1.5),
            run_time=2.0,
            rate_func=linear
        )
        # Step 3: Color Reaction (2s)
        # Acid: Blue bottom turns Red
        # Base: Red bottom turns Blue
        # Neutral: Stays Purple (Dummy animation for timing consistency)
        self.play(
            acid_strip_bottom.animate.set_fill(RED),
            base_strip_bottom.animate.set_fill(BLUE),
            neutral_strip_bottom.animate.set_fill(PURPLE), # No visual change
            run_time=2.0,
            rate_func=smooth
        )
        # Step 4: Show Rules/Mnemonic (2s)
        self.play(
            Write(rule_acid),
            Write(rule_base),
            Write(rule_neutral),
            run_time=2.0,
            rate_func=smooth
        )
        # Step 5: Emphasis/Wait (2.3s)
        # Highlight the changes
        box_acid = SurroundingRectangle(acid_strip, color=RED, buff=0.1)
        box_base = SurroundingRectangle(base_strip, color=BLUE, buff=0.1)
        self.play(
            Create(box_acid),
            Create(box_base),
            run_time=1.0
        )
        self.wait(1.388)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 10.388
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
