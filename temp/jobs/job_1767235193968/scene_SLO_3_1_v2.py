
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
                The error log indicates a Docker connectivity issue (Cannot connect to the Docker daemon), which suggests the rendering environment is not set up correctly to run the container. However, looking at the Python code, there is a logical bug in how the items VGroup is constructed.
        In the broken code:
        1. soap is defined as a RoundedRectangle.
        2. soap_text is created and grouped with soap into soap_group.
        3. However, when creating the items VGroup, the code uses soap (just the rectangle) instead of soap_group (rectangle + text).
        4. As a result, when items.arrange() runs, the text "Soap" remains at the origin while the rectangle moves, causing a visual glitch.
        I have corrected this by replacing soap with soap_group in the items definition.
                # Scene 3: The Litmus Test: Classifying Acids, Bases, and Neutrals - Part 1
                # 1. Setup Title
                title = Text("Litmus Pariksha (Litmus Test)", font_size=42, color=BLUE_B)
                title.to_edge(UP, buff=0.5)
                # 2. Create Item Icons (Geometric Primitives)
                # Lemon: Yellow circle with a small green stem
                lemon_body = Circle(radius=0.6, color=YELLOW, fill_opacity=0.8)
                lemon_stem = Line(start=ORIGIN, end=UP*0.2, color=GREEN, stroke_width=4).move_to(lemon_body.get_top())
                lemon = VGroup(lemon_body, lemon_stem)
                # Soap: Teal rounded rectangle
                soap = RoundedRectangle(corner_radius=0.2, width=1.4, height=0.9, color=TEAL, fill_opacity=0.8)
                soap_text = MathTex(r"\text{Soap}", font_size=20, color=WHITE).move_to(soap)
                soap_group = VGroup(soap, soap_text)
                # Water: Blue drop shape (Circle + Triangle approximation or just Circle)
                water_body = Circle(radius=0.6, color=BLUE, fill_opacity=0.6)
                water_label = MathTex(r"H_2O", font_size=24, color=WHITE).move_to(water_body)
                water = VGroup(water_body, water_label)
                # Milk: White carton (Rectangle)
                milk_body = Rectangle(width=1.0, height=1.4, color=WHITE, fill_opacity=0.8)
                milk_label = MathTex(r"\text{Milk}", font_size=20, color=BLACK).move_to(milk_body)
                milk = VGroup(milk_body, milk_label)
                # Soda: Red Can (Rectangle)
                soda_body = Rectangle(width=0.9, height=1.4, color=RED, fill_opacity=0.8)
                soda_label = MathTex(r"\text{Soda}", font_size=20, color=WHITE).move_to(soda_body)
                soda = VGroup(soda_body, soda_label)
                # Arrange all items
                # FIX: Used 'soap_group' instead of 'soap' so the text moves with the rectangle
                items = VGroup(lemon, soap_group, water, milk, soda)
                items.arrange(RIGHT, buff=1.0)
                items.shift(DOWN * 0.5)
                # 3. Create Magnifying Glass
                glass_rim = Circle(radius=1.0, color=WHITE, stroke_width=6)
                glass_lens = Circle(radius=1.0, color=BLUE_A, fill_opacity=0.2)
                handle = Line(
                    start=glass_rim.get_right() + DOWN * 0.5,
                    end=glass_rim.get_right() + DOWN * 0.5 + DR * 1.5,
                    color=GREY,
                    stroke_width=10
                )
                magnifier = VGroup(glass_lens, glass_rim, handle)
                magnifier.move_to(ORIGIN + UP*3) # Start off screen or high up
                # 4. Animation Sequence (Total ~19s)
                # Intro: Fade in Title and Items (3s)
                self.play(Write(title), run_time=2, rate_func=smooth)
                self.play(
                    FadeIn(items, shift=UP),
                    run_time=2,
                    rate_func=smooth
                )
                self.wait(1)
                # NARRATION: "Pillalu, manam roju tinedi..." (Kids, what we eat/drink...)
                # Action: Highlight diversity, then bring in magnifier.
                self.play(
                    magnifier.animate.move_to(lemon.get_center()),
                    run_time=1.5,
                    rate_func=smooth
                )
                # Focus on Lemon (Acid/Sour)
                # Effect: Scale up lemon slightly to simulate magnification
                self.play(
                    lemon.animate.scale(1.3),
                    magnifier.animate.scale(1.1),
                    run_time=1,
                    rate_func=smooth
                )
                sour_text = MathTex(r"\text{Sour}", color=YELLOW).next_to(magnifier, UP)
                acid_text = MathTex(r"\text{Acid}", color=RED).next_to(lemon, DOWN, buff=0.5)
                self.play(Write(sour_text), run_time=1)
                self.wait(0.5)
                self.play(
                    Transform(sour_text, acid_text),
                    run_time=1.5
                )
                self.wait(1)
                # Reset Lemon
                self.play(
                    lemon.animate.scale(1/1.3),
                    FadeOut(sour_text), # which is now acid_text
                    run_time=1,
                    rate_func=smooth
                )
                # Move to Soap (Base/Bitter)
                self.play(
                    magnifier.animate.move_to(soap_group.get_center()),
                    run_time=1.5,
                    rate_func=smooth
                )
                self.play(
                    soap_group.animate.scale(1.3),
                    run_time=1,
                    rate_func=smooth
                )
                bitter_text = MathTex(r"\text{Bitter}", color=TEAL).next_to(magnifier, UP)
                base_text = MathTex(r"\text{Base}", color=BLUE).next_to(soap_group, DOWN, buff=0.5)
                self.play(Write(bitter_text), run_time=1)
                self.wait(0.5)
                self.play(
                    Transform(bitter_text, base_text),
                    run_time=1.5
                )
                # Conclusion: Litmus Strip visualization
                # Reset Soap
                self.play(
                    soap_group.animate.scale(1/1.3),
                    FadeOut(bitter_text),
                    magnifier.animate.move_to(ORIGIN + UP*2).scale(0.5).set_opacity(0),
                    run_time=1.5,
                    rate_func=smooth
                )
                # Final Text: Litmus Test
                final_label = MathTex(r"\text{Litmus Test}", font_size=60, color=GOLD)
                final_label.move_to(DOWN * 2.5)
                self.play(
                    Write(final_label),
                    run_time=1.5,
                    rate_func=smooth
                )
                self.wait(2)
        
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
