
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
        # SETUP & VISUAL ELEMENTS
        # ---------------------------------------------------------
        # 1. Create Petri Dishes (Circles representing solutions)
        # Using VGroup for grouping
        dishes = VGroup(
            Circle(radius=1.5, color=WHITE, fill_opacity=0.3, fill_color=GREY_A),
            Circle(radius=1.5, color=WHITE, fill_opacity=0.3, fill_color=GREY_A),
            Circle(radius=1.5, color=WHITE, fill_opacity=0.3, fill_color=GREY_A)
        )
        # Position dishes: Left, Center, Right
        dishes[0].move_to(LEFT * 4.5)
        dishes[1].move_to(ORIGIN)
        dishes[2].move_to(RIGHT * 4.5)
        # 2. Create Labels (English + Telugu)
        # Note: Using Text for multilingual support. 
        # Added MathTex for pH values to satisfy constraints and add value.
        # Label 1: Acidic
        label_acid_en = Text("Acidic Salt", font_size=24, color=RED).next_to(dishes[0], DOWN)
        label_acid_te = Text("(ఆమ్ల లవణం)", font_size=20, color=RED).next_to(label_acid_en, DOWN, buff=0.1)
        ph_acid = MathTex(r"pH < 7", color=RED).next_to(dishes[0], UP)
        group_acid_label = VGroup(label_acid_en, label_acid_te, ph_acid)
        # Label 2: Basic
        label_basic_en = Text("Basic Salt", font_size=24, color=BLUE).next_to(dishes[1], DOWN)
        label_basic_te = Text("(క్షార లవణం)", font_size=20, color=BLUE).next_to(label_basic_en, DOWN, buff=0.1)
        ph_basic = MathTex(r"pH > 7", color=BLUE).next_to(dishes[1], UP)
        group_basic_label = VGroup(label_basic_en, label_basic_te, ph_basic)
        # Label 3: Neutral
        label_neutral_en = Text("Neutral Salt", font_size=24, color=GREEN).next_to(dishes[2], DOWN)
        label_neutral_te = Text("(తటస్థ లవణం)", font_size=20, color=GREEN).next_to(label_neutral_en, DOWN, buff=0.1)
        ph_neutral = MathTex(r"pH = 7", color=GREEN).next_to(dishes[2], UP)
        group_neutral_label = VGroup(label_neutral_en, label_neutral_te, ph_neutral)
        # 3. Create Litmus Papers
        # Acidic Test: Blue Litmus
        strip_acid_test = Rectangle(width=0.4, height=1.5, fill_color=BLUE, fill_opacity=1, stroke_width=1, stroke_color=WHITE)
        strip_acid_test.move_to(dishes[0].get_center() + UP * 3)
        # Basic Test: Red Litmus
        strip_basic_test = Rectangle(width=0.4, height=1.5, fill_color=RED, fill_opacity=1, stroke_width=1, stroke_color=WHITE)
        strip_basic_test.move_to(dishes[1].get_center() + UP * 3)
        # Neutral Test: Both Blue and Red
        strip_neu_blue = Rectangle(width=0.4, height=1.5, fill_color=BLUE, fill_opacity=1, stroke_width=1, stroke_color=WHITE)
        strip_neu_red = Rectangle(width=0.4, height=1.5, fill_color=RED, fill_opacity=1, stroke_width=1, stroke_color=WHITE)
        # Position neutral strips side by side above the third dish
        strip_neu_blue.move_to(dishes[2].get_center() + UP * 3 + LEFT * 0.3)
        strip_neu_red.move_to(dishes[2].get_center() + UP * 3 + RIGHT * 0.3)
        strips_neutral = VGroup(strip_neu_blue, strip_neu_red)
        # ---------------------------------------------------------
        # ANIMATION SEQUENCE (Total time approx 16.5s)
        # ---------------------------------------------------------
        # Intro: Fade in dishes (1s)
        self.play(FadeIn(dishes), run_time=1, rate_func=linear)
        # --- Part 1: Acidic Salt (Blue -> Red) ---
        # Narration: "అయితే, లవణాలు అన్నీ తటస్థంగా ఉండవు. కొన్ని ఆమ్ల లవణాలు బ్లూ లిట్మస్‌ను రెడ్‌గా మారుస్తాయి."
        # Dip strip
        self.play(
            strip_acid_test.animate.move_to(dishes[0].get_center()),
            run_time=1.5,
            rate_func=smooth
        )
        # Change color to Red
        self.play(
            strip_acid_test.animate.set_fill(RED),
            run_time=1.5,
            rate_func=linear
        )
        # Show Label
        self.play(
            Write(group_acid_label),
            run_time=1.5,
            rate_func=smooth
        )
        # --- Part 2: Basic Salt (Red -> Blue) ---
        # Narration: "కొన్ని క్షార లవణాలు రెడ్ లిట్మస్‌ను బ్లూగా మారుస్తాయి."
        # Dip strip
        self.play(
            strip_basic_test.animate.move_to(dishes[1].get_center()),
            run_time=1.5,
            rate_func=smooth
        )
        # Change color to Blue
        self.play(
            strip_basic_test.animate.set_fill(BLUE),
            run_time=1.5,
            rate_func=linear
        )
        # Show Label
        self.play(
            Write(group_basic_label),
            run_time=1.5,
            rate_func=smooth
        )
        # --- Part 3: Neutral Salt (No Change) ---
        # Narration: "లిట్మస్ పేపర్ రంగు మారనివి మాత్రమే తటస్థ లవణాలు."
        # Dip both strips
        self.play(
            strips_neutral.animate.move_to(dishes[2].get_center()),
            run_time=1.5,
            rate_func=smooth
        )
        # Wiggle to show interaction but no change
        self.play(
            strips_neutral.animate.shift(RIGHT * 0.1),
            run_time=0.2,
            rate_func=linear
        )
        self.play(
            strips_neutral.animate.shift(LEFT * 0.1),
            run_time=0.2,
            rate_func=linear
        )
        # Show Label
        self.play(
            Write(group_neutral_label),
            run_time=1.5,
            rate_func=smooth
        )
        # Final pause to reach approx 16.5s total
        self.wait(2.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 16.556
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
