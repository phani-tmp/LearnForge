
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
                # 1. Setup Objects
        # Colors representing clear liquids (Water-like)
        CLEAR_LIQUID_COLOR = BLUE_A 
        GLASS_COLOR = GREY_B
        # Title
        title = MathTex(r"\text{Indicator: Phenolphthalein}")
        title.to_edge(UP)
        # Test Tube (Acid)
        # Constructing a U-shaped tube using lines and arc
        tube_left = Line(UP * 1.5, DOWN * 0.5).move_to(LEFT * 0.5 + UP * 0.5)
        tube_right = Line(UP * 1.5, DOWN * 0.5).move_to(RIGHT * 0.5 + UP * 0.5)
        tube_bottom = Arc(radius=0.5, start_angle=PI, angle=-PI, color=GLASS_COLOR).next_to(tube_left, DOWN, buff=0).shift(RIGHT * 0.5)
        # Adjusting lines to match arc
        tube_left.put_start_and_end_on(UL + LEFT*0.5 + DOWN*0.5, tube_bottom.get_start())
        tube_right.put_start_and_end_on(UR + RIGHT*0.5 + DOWN*0.5, tube_bottom.get_end())
        test_tube_glass = VGroup(tube_left, tube_right, tube_bottom).set_stroke(GLASS_COLOR, 4)
        # Liquid inside the tube (Acid - Initially Clear)
        acid_level = Rectangle(width=1.0, height=1.5)
        acid_level.set_stroke(width=0)
        acid_level.set_fill(CLEAR_LIQUID_COLOR, opacity=0.3)
        acid_level.move_to(test_tube_glass.get_bottom() + UP * 0.75)
        # Masking the liquid to fit the rounded DOWN (simplified visual)
        acid_label = MathTex(r"\text{Acid}", font_size=24).move_to(acid_level.get_center())
        test_tube_group = VGroup(test_tube_glass, acid_level, acid_label).move_to(DOWN * 0.5)
        # Phenolphthalein Bottle
        bottle_body = Rectangle(width=1.2, height=1.8, color=GLASS_COLOR).set_fill(BLACK, opacity=0.5)
        bottle_neck = Rectangle(width=0.4, height=0.6, color=GLASS_COLOR).next_to(bottle_body, UP, buff=0)
        bottle_liquid = Rectangle(width=1.1, height=1.0).set_stroke(width=0).set_fill(CLEAR_LIQUID_COLOR, opacity=0.3).move_to(bottle_body.get_bottom() + UP*0.55)
        bottle_label = MathTex(r"\text{Ph}", font_size=36).move_to(bottle_body.get_center())
        bottle_group = VGroup(bottle_neck, bottle_body, bottle_liquid, bottle_label)
        bottle_group.next_to(test_tube_group, LEFT, buff=2)
        # Dropper (for the action)
        dropper_tube = Rectangle(width=0.1, height=1.0, color=GLASS_COLOR).set_fill(GLASS_COLOR, 0.2)
        dropper_bulb = Circle(radius=0.15, color=GREY).set_fill(GREY, 1).next_to(dropper_tube, UP, buff=-0.05)
        dropper = VGroup(dropper_tube, dropper_bulb)
        # The Drop
        drop = Circle(radius=0.08, color=CLEAR_LIQUID_COLOR).set_fill(CLEAR_LIQUID_COLOR, 0.8)
        # Final Text / Equation
        # Using MathTex for the equation part
        equation = MathTex(
            r"\text{Acid} + \text{Phenolphthalein} \rightarrow \text{No Change (Colorless)}"
        ).scale(0.8).to_edge(DOWN, buff=1.0)
        # Telugu Text (Using Text class for unicode support, fallback to MathTex if fonts missing in environment)
        # Note: In standard Manim, Text() requires system fonts. 
        telugu_text = Text("రంగు మారదు", font_size=32, color=YELLOW).next_to(equation, DOWN, buff=0.2)
        # 2. Animation Sequence (Total ~14.4s)
        # 0s - 2s: Intro
        self.play(Write(title), run_time=1, rate_func=smooth)
        self.play(
            FadeIn(test_tube_group),
            FadeIn(bottle_group),
            run_time=1,
            rate_func=smooth
        )
        # 2s - 5s: Prepare to drop
        # Move bottle up and spawn dropper (simulating taking lid off/using dropper)
        self.play(
            bottle_group.animate.shift(LEFT * 0.5),
            FadeIn(dropper, shift=DOWN),
            run_time=1.5,
            rate_func=smooth
        )
        self.play(
            dropper.animate.next_to(test_tube_group, UP, buff=0.5),
            run_time=1.5,
            rate_func=smooth
        )
        # 5s - 8s: Dropping action
        drop.next_to(dropper, DOWN, buff=0)
        self.play(FadeIn(drop, scale=0.1), run_time=0.5)
        # Drop falls
        self.play(
            drop.animate.move_to(acid_level.get_top() + DOWN*0.2),
            run_time=1.0,
            rate_func=linear
        )
        # Splash/Merge effect (FadeOut drop, Flash liquid)
        self.play(
            FadeOut(drop),
            acid_level.animate.set_fill(CLEAR_LIQUID_COLOR, opacity=0.4), # Slight opacity change to show mixing
            run_time=0.5
        )
        self.play(
            acid_level.animate.set_fill(CLEAR_LIQUID_COLOR, opacity=0.3), # Return to normal
            run_time=1.0
        )
        # 8s - 14.444s: Conclusion and Text
        # Show equation
        self.play(Write(equation), run_time=2.0, rate_func=smooth)
        # Highlight "No Change"
        # We create a box around the test tube to emphasize it looks the same
        emphasis_box = SurroundingRectangle(test_tube_group, color=YELLOW, buff=0.2)
        self.play(
            Create(emphasis_box),
            Write(telugu_text),
            run_time=2.0,
            rate_func=smooth
        )
        self.wait(2.444) # Padding to reach ~14.444s total
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 14.444
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
