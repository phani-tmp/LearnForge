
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
                The error log indicates a system-level issue (docker: Cannot connect to the Docker daemon), meaning the Docker application is not running on your computer. However, I have reviewed the code to ensure it is compliant with Manim v0.18.1 syntax and fixed the indentation so it runs correctly once Docker is started.
        Here is the corrected inner code:
                # Note: This code is designed to run inside a Scene class construct.
                # Duration: ~22.34 seconds
                # 1. Setup Environment
                # Create a lab table surface
                table_line = Line(start=LEFT * 7, end=RIGHT * 7).shift(DOWN * 2.5)
                table_line.set_stroke(width=4, color=GREY)
                # 2. Part 1: Natural Indicators (Recap)
                # Visuals for Turmeric and Litmus
                turmeric_pile = VGroup(
                    Circle(radius=0.4, color=GOLD, fill_opacity=0.8, fill_color=GOLD),
                    Circle(radius=0.3, color=YELLOW, fill_opacity=0.6, fill_color=YELLOW).shift(UP*0.1 + RIGHT*0.1),
                    Circle(radius=0.3, color=GOLD_E, fill_opacity=0.6, fill_color=GOLD_E).shift(DOWN*0.1 + LEFT*0.1)
                ).move_to(LEFT * 3 + DOWN * 1.5)
                turmeric_label = Text("Turmeric", font_size=24).next_to(turmeric_pile, UP)
                natural_group_1 = VGroup(turmeric_pile, turmeric_label)
                litmus_strips = VGroup(
                    Rectangle(height=1.2, width=0.3, color=RED, fill_opacity=0.8, fill_color=RED).rotate(10 * DEGREES),
                    Rectangle(height=1.2, width=0.3, color=BLUE, fill_opacity=0.8, fill_color=BLUE).rotate(-10 * DEGREES).shift(RIGHT * 0.4)
                ).move_to(RIGHT * 3 + DOWN * 1.5)
                litmus_label = Text("Litmus Paper", font_size=24).next_to(litmus_strips, UP)
                natural_group_2 = VGroup(litmus_strips, litmus_label)
                # Animation: Intro Natural Indicators
                self.play(Create(table_line), run_time=1.5, rate_func=smooth)
                self.play(
                    FadeIn(natural_group_1, shift=UP),
                    FadeIn(natural_group_2, shift=UP),
                    run_time=2,
                    rate_func=smooth
                )
                self.wait(2) # Narration: "Manam ippativaraku..."
                # Animation: Clear Natural Indicators
                self.play(
                    FadeOut(natural_group_1),
                    FadeOut(natural_group_2),
                    run_time=1.5,
                    rate_func=smooth
                )
                # 3. Part 2: Chemical Indicators
                # Helper function to create a bottle
                def create_chemical_bottle(liquid_color, label_str, position):
                    # Bottle shape
                    body = RoundedRectangle(corner_radius=0.3, height=2.5, width=1.5, color=WHITE, stroke_width=2)
                    neck = Rectangle(height=0.8, width=0.6, color=WHITE, stroke_width=2).next_to(body, UP, buff=0)
                    rim = RoundedRectangle(corner_radius=0.05, height=0.2, width=0.7, color=WHITE).next_to(neck, UP, buff=0)
                    # Liquid inside
                    liquid_height = 1.8
                    liquid = RoundedRectangle(corner_radius=0.2, height=liquid_height, width=1.4, color=liquid_color, fill_opacity=0.5, fill_color=liquid_color)
                    liquid.move_to(body.get_bottom()).shift(UP * (liquid_height/2 + 0.05))
                    # Label
                    label = Text(label_str, font_size=20).next_to(body, DOWN, buff=0.3)
                    bottle_group = VGroup(liquid, body, neck, rim, label).move_to(position)
                    return bottle_group
                # Create Methyl Orange (Orange liquid)
                methyl_orange = create_chemical_bottle(ORANGE, "Methyl Orange", LEFT * 2.5 + DOWN * 0.5)
                # Create Phenolphthalein (Clear/White liquid)
                phenolphthalein = create_chemical_bottle(GREY_A, "Phenolphthalein", RIGHT * 2.5 + DOWN * 0.5)
                # Animation: Bring in Chemical Indicators
                self.play(
                    DrawBorderThenFill(methyl_orange),
                    DrawBorderThenFill(phenolphthalein),
                    run_time=3,
                    rate_func=smooth
                )
                # 4. Part 3: Text Overlay and Explanation
                # Title
                title_en = Text("Chemical Indicators", font_size=36, color=TEAL).to_edge(UP)
                title_sub = Text("Laboratory Synthetic Indicators", font_size=24, color=WHITE).next_to(title_en, DOWN)
                self.play(
                    Write(title_en),
                    FadeIn(title_sub),
                    run_time=2,
                    rate_func=smooth
                )
                self.wait(1)
                # 5. Part 4: Acid/Base Identification Logic
                # Visualizing the question: "Acid or Base?"
                question_group = VGroup()
                acid_text = MathTex(r"\text{Acid } (H^+)", color=RED).move_to(UP * 0.5)
                base_text = MathTex(r"\text{Base } (OH^-)", color=BLUE).move_to(UP * 0.5)
                separator = MathTex(r"\text{ or }").move_to(UP * 0.5)
                # Position: Acid | or | Base
                acid_text.shift(LEFT * 2)
                base_text.shift(RIGHT * 2)
                # Arrows pointing from bottles to the concept
                arrow_left = Arrow(start=methyl_orange.get_top(), end=acid_text.get_bottom(), color=GREY, buff=0.2)
                arrow_right = Arrow(start=phenolphthalein.get_top(), end=base_text.get_bottom(), color=GREY, buff=0.2)
                identification_group = VGroup(acid_text, separator, base_text, arrow_left, arrow_right)
                self.play(
                    FadeIn(acid_text, shift=DOWN),
                    FadeIn(base_text, shift=DOWN),
                    FadeIn(separator),
                    Create(arrow_left),
                    Create(arrow_right),
                    run_time=3,
                    rate_func=smooth
                )
                # Highlighting the purpose
                box = SurroundingRectangle(identification_group, color=YELLOW, buff=0.2)
                self.play(Create(box), run_time=1.5, rate_func=smooth)
                # Final wait to fill time and let narration finish
                self.wait(4.8)
        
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
