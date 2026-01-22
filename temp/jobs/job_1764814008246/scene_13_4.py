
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
        # Setup
        # ---------------------------------------------------------
        # Define the vector values (1 for positive, -1 for negative)
        # Pattern: Pos, Neg, Pos, Pos, Neg, Neg, Pos, Neg, Pos, Pos
        values = [1, -1, 1, 1, -1, -1, 1, -1, 1, 1]
        num_squares = len(values)
        square_size = 0.8
        buff_size = 0.1
        # Create the vector (Row of squares)
        vector_group = VGroup()
        for val in values:
            sq = Square(side_length=square_size)
            sq.set_stroke(WHITE, width=2)
            # Initial state: Positives are BLUE, Negatives are RED
            if val > 0:
                sq.set_fill(BLUE, opacity=0.8)
            else:
                sq.set_fill(RED, opacity=0.8)
            vector_group.add(sq)
        vector_group.arrange(RIGHT, buff=buff_size)
        vector_group.move_to(ORIGIN)
        # Labels
        relu_label = Text("ReLU Activation", font_size=36, color=YELLOW)
        relu_label.next_to(vector_group, UP, buff=1.0)
        # The Equation
        equation_text = Text("max(0, xW1 + b1)", font="Consolas", font_size=40)
        equation_text.next_to(vector_group, DOWN, buff=1.5)
        # Explanatory text for non-linearity
        nonlinear_text = Text("Non-Linearity", font_size=24, color=GREY_A)
        nonlinear_text.next_to(relu_label, UP, buff=0.2)
        # Zeros overlay (to appear on negative squares)
        zeros_group = VGroup()
        for i, val in enumerate(values):
            if val < 0:
                z = Text("0", font_size=30, color=GREY_B)
                z.move_to(vector_group[i].get_center())
                zeros_group.add(z)
        # Animations
        # ---------------------------------------------------------
        # 1. Intro: Show the wide vector from the previous step (approx 2s)
        # Narration: "Sandwiched between these two linear layers..."
        self.play(
            FadeIn(vector_group, shift=UP),
            run_time=2.0
        )
        self.wait(1.0)
        # 2. Introduce ReLU Label (approx 2s)
        # Narration: "...is a ReLU activation function."
        self.play(
            Write(relu_label),
            FadeIn(nonlinear_text, shift=DOWN),
            run_time=1.5
        )
        self.wait(0.5)
        # 3. The Activation Action (approx 4s)
        # Narration: "This introduces non-linearity by zeroing out negative values..."
        # Create animations list: Negatives turn dark, Positives pulse
        animations = []
        # Animate negative squares turning off (Red -> Dark Grey)
        for i, val in enumerate(values):
            sq = vector_group[i]
            if val < 0:
                animations.append(
                    sq.animate.set_fill(GREY_E, opacity=0.3).set_stroke(GREY, width=1)
                )
            else:
                # Subtle pulse for positive values to show they are preserved
                animations.append(
                    sq.animate.set_fill(BLUE_A, opacity=1.0).set_stroke(WHITE, width=3)
                )
        self.play(*animations, run_time=2.0)
        # Add the '0' text to the zeroed out squares
        self.play(
            FadeIn(zeros_group, scale=0.5),
            run_time=1.0
        )
        # Reset positive squares to normal style (optional, for cleanliness)
        reset_anims = []
        for i, val in enumerate(values):
            if val > 0:
                sq = vector_group[i]
                reset_anims.append(
                    sq.animate.set_fill(BLUE, opacity=0.8).set_stroke(WHITE, width=2)
                )
        self.play(*reset_anims, run_time=1.0)
        # 4. Show the Equation and Conclusion (approx 6.3s)
        # Narration: "...allowing the model to learn complex, abstract features..."
        self.play(
            Write(equation_text),
            run_time=2.0
        )
        # Highlight the "max(0, ...)" part logic visually
        rect = SurroundingRectangle(equation_text, color=BLUE, buff=0.2)
        self.play(Create(rect), run_time=1.5)
        self.wait(2.856) # Pad to reach ~15.356s total
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 15.356
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
