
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
                # Scene 2: Testing with Indicators: Turmeric and Litmus Paper - Part 1
                # Setup: Define colors and basic shapes
                turmeric_color = YELLOW
                paper_color = WHITE
                soap_color = TEAL
                reaction_color = RED
                text_color = WHITE
                # 1. VISUALIZATION: TURMERIC POWDER TO PASTE
                # Create a cluster of dots to represent powder
                powder_particles = VGroup(*[
                    Dot(radius=0.08, color=turmeric_color).shift(
                        np.array([np.random.uniform(-0.8, 0.8), np.random.uniform(-0.5, 0.5), 0])
                    ) for _ in range(60)
                ]).move_to(ORIGIN)
                powder_label = MathTex(r"\text{Turmeric Powder}", color=turmeric_color).next_to(powder_particles, UP)
                self.play(
                    FadeIn(powder_particles, shift=UP),
                    Write(powder_label),
                    run_time=2,
                    rate_func=linear
                )
                # Transform powder into a paste (Solid Circle)
                paste_blob = Circle(radius=0.8, color=turmeric_color, fill_opacity=1).move_to(ORIGIN)
                # FIX: 'Drop' is not a defined Manim class. Using 'Circle' instead to represent the water drop.
                water_drop = Circle(radius=0.2, color=BLUE, fill_opacity=0.5).move_to(UP * 2)
                self.play(
                    MoveAlongPath(water_drop, Line(UP*2, ORIGIN)),
                    run_time=1,
                    rate_func=linear
                )
                self.play(
                    FadeOut(water_drop),
                    ReplacementTransform(powder_particles, paste_blob),
                    run_time=1.5,
                    rate_func=smooth
                )
                # 2. PAINTING THE PAPER
                # Move paste to side, bring in paper
                paper_sheet = Rectangle(width=4, height=5, color=GREY_A, fill_color=paper_color, fill_opacity=1)
                paper_sheet.move_to(ORIGIN)
                self.play(
                    FadeOut(powder_label),
                    paste_blob.animate.scale(0.5).to_corner(UL),
                    FadeIn(paper_sheet, shift=UP),
                    run_time=1.5
                )
                # Create a "brushing" effect to turn paper yellow
                # We use a yellow rectangle that gets revealed
                yellow_coating = Rectangle(width=4, height=5, color=turmeric_color, fill_opacity=1).move_to(paper_sheet)
                # Create a mask or simply wipe it
                self.play(
                    Create(yellow_coating, run_time=2.5, rate_func=linear),
                    paste_blob.animate.move_to(paper_sheet.get_corner(DR)).set_opacity(0), # Simulate using up the paste
                )
                # 3. THE REACTION (SOAP DROP)
                # Create a soap drop
                soap_drop = Circle(radius=0.2, color=soap_color, fill_opacity=0.8)
                soap_drop.move_to(UP * 3)
                soap_label = MathTex(r"\text{Soap (Base)}", color=soap_color).next_to(soap_drop, RIGHT)
                self.play(
                    FadeIn(soap_drop),
                    Write(soap_label),
                    run_time=1
                )
                # Drop falls
                self.play(
                    soap_drop.animate.move_to(paper_sheet.get_center()),
                    run_time=1,
                    rate_func=linear
                )
                # Reaction: Spot turns red
                reaction_spot = Circle(radius=1.2, color=reaction_color, fill_opacity=1).move_to(paper_sheet.get_center())
                # FIX: 'maroon' is not defined by default (case sensitive). Using 'MAROON'.
                reaction_spot.set_stroke(color=MAROON, width=4)
                self.play(
                    FadeOut(soap_drop),
                    ReplacementTransform(soap_drop.copy(), reaction_spot), # Use copy to avoid error if obj is removed
                    paper_sheet.animate.set_stroke(color=YELLOW), # Just to keep paper defined
                    run_time=0.5,
                    rate_func=smooth
                )
                # 4. TEXT OVERLAY & EXPLANATION
                # Text: Natural Indicator
                indicator_text = MathTex(r"\textbf{Natural Indicator}", color=GOLD).scale(1.2)
                indicator_text.to_edge(UP)
                indicator_bg = SurroundingRectangle(indicator_text, color=BLACK, fill_opacity=0.8, buff=0.2)
                self.play(
                    FadeIn(indicator_bg),
                    Write(indicator_text),
                    run_time=1
                )
                # Chemical Logic Equation at bottom
                chem_eq = MathTex(
                    r"\text{Turmeric}", r" + ", r"\text{Base}", r"\rightarrow", r"\text{Red Color}"
                )
                chem_eq.set_color_by_tex("Turmeric", YELLOW)
                chem_eq.set_color_by_tex("Base", TEAL)
                chem_eq.set_color_by_tex("Red", RED)
                chem_eq.next_to(paper_sheet, DOWN)
                self.play(
                    Write(chem_eq),
                    run_time=2,
                    rate_func=smooth
                )
                # Highlight the red spot
                self.play(
                    Indicate(reaction_spot, color=RED_E, scale_factor=1.2),
                    run_time=1.5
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
