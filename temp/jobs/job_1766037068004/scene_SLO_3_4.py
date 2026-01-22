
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

class MyScene(MovingCameraScene):
    def construct(self):
        # NO HEADER - Handled by UI
        
        # Main Content
        # Scene 3: Attention Calculation and Up-Projections (W_UQ, W_UK)
        # 1. VISUAL SETUP: Central Attention Core
        # A glowing core represented by concentric circles
        core_outer = Circle(radius=1.6, color=YELLOW, stroke_opacity=0.6, stroke_width=2)
        core_inner = Circle(radius=1.3, color=YELLOW, fill_opacity=0.3, stroke_width=0)
        core_center = Circle(radius=0.3, color=WHITE, fill_opacity=0.9, stroke_width=0).set_opacity(0) # For pulse
        attention_core = VGroup(core_outer, core_inner, core_center).move_to(ORIGIN)
        # 2. VISUAL SETUP: Matrices W_UQ and W_UK
        # Function to create semi-transparent matrix visuals
        def create_matrix_visual(label_text, color):
            # Frame
            rect = Rectangle(height=2.2, width=1.6, color=color, fill_opacity=0.2, stroke_width=3)
            # Abstract grid lines to signify "Matrix"
            h_line = Line(rect.get_left(), rect.get_right(), color=color, stroke_opacity=0.4)
            v_line = Line(rect.get_top(), rect.get_bottom(), color=color, stroke_opacity=0.4)
            # Label
            label = Text(label_text, font_size=24, color=WHITE).move_to(rect.get_center())
            return VGroup(rect, h_line, v_line, label)
        w_uq_matrix = create_matrix_visual("W_UQ", BLUE).move_to(LEFT * 4.5)
        w_uk_matrix = create_matrix_visual("W_UK", GREEN).move_to(RIGHT * 4.5)
        # 3. VISUAL SETUP: Formula
        # "Score = (W_UQ c_Q)^T (W_UK c_KV)"
        # Using t2c to color match the matrices
        formula_text = Text(
            "Score = (W_UQ c_Q)^T (W_UK c_KV)",
            font_size=36,
            color=WHITE,
            t2c={"W_UQ": BLUE, "W_UK": GREEN}
        ).move_to(UP * 3.0)
        # ---------------------------------------------------------
        # ANIMATION SEQUENCE (Total approx ~15s)
        # ---------------------------------------------------------
        # Narr: "To reconstruct the data for attention without expanding memory..."
        # Action: Fade in the central attention core
        self.play(
            FadeIn(attention_core, scale=0.8),
            run_time=2.0
        )
        # Narr: "...we use Up-Projection matrices, W-UQ and W-UK."
        # Action: Matrices slide in from the sides
        self.play(
            FadeIn(w_uq_matrix, shift=RIGHT * 1.5),
            FadeIn(w_uk_matrix, shift=LEFT * 1.5),
            run_time=2.0
        )
        self.wait(1.0)
        # Narr: "Through 'Absorbed Matrix Multiplication,' these projections merge directly..."
        # Action: Matrices move to center and absorb into the core
        # We transform them into the core while scaling down to simulate absorption
        self.play(
            w_uq_matrix.animate.move_to(ORIGIN).scale(0.1).set_opacity(0),
            w_uk_matrix.animate.move_to(ORIGIN).scale(0.1).set_opacity(0),
            # Core pulses white to show energy absorption
            core_inner.animate.set_color(WHITE).set_opacity(0.8),
            core_center.animate.set_opacity(1).scale(1.5),
            run_time=3.0
        )
        # Narr: "...into the attention calculation."
        # Action: Core settles back to normal, Formula appears
        self.play(
            core_inner.animate.set_color(YELLOW).set_opacity(0.3),
            core_center.animate.set_opacity(0).scale(1/1.5),
            Write(formula_text),
            run_time=2.0
        )
        # Hold to let the viewer read the formula
        self.wait(3.0)
        # Fade out scene elements
        self.play(
            FadeOut(attention_core),
            FadeOut(formula_text),
            run_time=2.0
        )
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 14.972
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
