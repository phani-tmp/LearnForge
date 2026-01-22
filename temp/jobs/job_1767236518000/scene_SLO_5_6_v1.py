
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
                # 1. SETUP SPLIT SCREEN
        separator = Line(UP * 4, DOWN * 4).set_stroke(GREY, 2)
        self.play(Create(separator), run_time=1.0, rate_func=smooth)
        # 2. LEFT SIDE: THE SETUP (The "Secret")
        # Create the Knife
        handle = Rectangle(height=0.4, width=1.5, fill_color=GREY, fill_opacity=1).set_stroke(width=0)
        blade_points = [
            handle.get_right() + UP * 0.2, # Top left of blade
            handle.get_right() + RIGHT * 2 + UP * 0.2, # Top tip
            handle.get_right() + RIGHT * 2 + DOWN * 0.2, # Bottom tip
            handle.get_right() + DOWN * 0.2 # Bottom left of blade
        ]
        # Make blade pointier
        blade_poly = Polygon(
            handle.get_right() + UP * 0.2,
            handle.get_right() + RIGHT * 2.5, # Point
            handle.get_right() + DOWN * 0.2,
            fill_color=WHITE, fill_opacity=0.5
        ).set_stroke(WHITE, 1)
        knife = VGroup(handle, blade_poly).rotate(PI/2).move_to(LEFT * 3.5 + UP * 2)
        # Create the Beaker with Methyl Orange (represented by GOLD color)
        beaker_glass = VGroup(
            Line(LEFT * 0.8, LEFT * 0.8 + DOWN * 1.5),
            Line(LEFT * 0.8 + DOWN * 1.5, RIGHT * 0.8 + DOWN * 1.5),
            Line(RIGHT * 0.8 + DOWN * 1.5, RIGHT * 0.8)
        ).set_stroke(WHITE, 2).move_to(LEFT * 3.5 + DOWN * 1.5)
        liquid = Rectangle(width=1.4, height=1.0, fill_color=GOLD, fill_opacity=0.8).set_stroke(width=0)
        liquid.move_to(beaker_glass.get_bottom() + UP * 0.6)
        liquid_label = Text("Methyl Orange", font_size=20, color=GOLD).next_to(beaker_glass, DOWN)
        # Animation: Show Setup
        self.play(
            FadeIn(knife),
            Create(beaker_glass),
            FadeIn(liquid),
            Write(liquid_label),
            run_time=2.0,
            rate_func=smooth
        )
        # Animation: Dip the knife (The Trick)
        self.wait(0.5)
        # Move knife down into liquid
        self.play(
            knife.animate.shift(DOWN * 2.8),
            run_time=1.5,
            rate_func=smooth
        )
        # Coat the blade (Change blade color to GOLD)
        coated_blade = blade_poly.copy().set_fill(GOLD, opacity=0.8).set_stroke(GOLD, 1)
        # We replace the blade part of the group visually
        self.play(
            Transform(blade_poly, coated_blade),
            run_time=0.5
        )
        # Move knife up (Secret is ready)
        self.play(
            knife.animate.shift(UP * 2.8),
            run_time=1.5,
            rate_func=smooth
        )
        # 3. RIGHT SIDE: THE CHEMISTRY
        # Chemical Formula
        # Acid + Methyl Orange -> Red Color
        formula_1 = MathTex(r"\text{Acid}", r" + ", r"\text{Methyl Orange}")
        formula_1.set_color_by_tex("Methyl Orange", GOLD)
        formula_1.move_to(RIGHT * 3.5 + UP * 1)
        arrow = MathTex(r"\downarrow").next_to(formula_1, DOWN)
        formula_2 = MathTex(r"\text{Red Solution}")
        formula_2.set_color(RED).next_to(arrow, DOWN)
        self.play(
            Write(formula_1),
            run_time=2.0,
            rate_func=linear
        )
        # 4. THE EXECUTION (Cutting the Lemon)
        # Clean up left side slightly to make room for lemon, keep knife
        self.play(
            FadeOut(beaker_glass),
            FadeOut(liquid),
            FadeOut(liquid_label),
            run_time=1.0
        )
        # Introduce Lemon
        lemon_body = Ellipse(width=2.0, height=1.5, color=YELLOW, fill_opacity=1).set_stroke(WHITE, 1)
        lemon_stem = Line(lemon_body.get_left(), lemon_body.get_left() + LEFT*0.2, color=GREEN, stroke_width=4)
        lemon = VGroup(lemon_body, lemon_stem).move_to(LEFT * 3.5 + DOWN * 1)
        acid_label = MathTex(r"\text{Citric Acid}").scale(0.6).next_to(lemon, DOWN).set_color(YELLOW)
        self.play(
            FadeIn(lemon),
            Write(acid_label),
            run_time=1.5
        )
        # Animation: Knife moves to cut lemon
        self.play(
            knife.animate.next_to(lemon, UP, buff=0),
            run_time=1.5,
            rate_func=smooth
        )
        # Animation: The Cut
        # Knife moves down through lemon
        self.play(
            knife.animate.shift(DOWN * 1.5),
            run_time=0.5,
            rate_func=linear
        )
        # Animation: The "Blood" (Reaction)
        # Create a red puddle/splatter on the lemon
        reaction_spot = Circle(radius=0.1, color=RED, fill_opacity=1).move_to(lemon.get_center())
        reaction_puddle = Ellipse(width=1.8, height=0.5, color=RED, fill_opacity=0.8).move_to(lemon.get_center())
        self.play(
            Transform(reaction_spot, reaction_puddle),
            # Show result on right side simultaneously
            Write(arrow),
            Write(formula_2),
            run_time=2.0,
            rate_func=smooth
        )
        # 5. CONCLUSION
        # Highlight that it's chemistry, not magic
        box = SurroundingRectangle(formula_2, color=RED, buff=0.2)
        self.play(
            Create(box),
            reaction_puddle.animate.set_opacity(1), # Make the red color more vivid
            run_time=1.5
        )
        # Final pause to fill time
        self.wait(5.0)
        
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
