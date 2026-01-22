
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
        # ---------------------------------------------------------------------
        # SCENE SETUP
        # ---------------------------------------------------------------------
        # 1. Define the Array Data
        # We use a standard example: [2, 7, 11, 15]
        array_values = [2, 7, 11, 15]
        # Create VGroups for squares and numbers
        squares = VGroup()
        nums = VGroup()
        # Construct the visual array
        for i, val in enumerate(array_values):
            # Create square
            sq = Square(side_length=1.2)
            sq.set_stroke(color=BLUE, width=4)
            sq.set_fill(color=BLACK, opacity=1) # Initially empty fill
            # Create number text
            nm = Text(str(val), font_size=36, color=WHITE)
            nm.move_to(sq.get_center())
            # Position
            if i > 0:
                sq.next_to(squares[i-1], RIGHT, buff=0.2)
                nm.move_to(sq.get_center())
            squares.add(sq)
            nums.add(nm)
        # Group the entire array and position it
        full_array = VGroup(squares, nums)
        full_array.move_to(DOWN * 1.0) # Shift down to leave room for target
        # 2. Define the Target
        target_val = 9
        target_circle = Circle(radius=0.7, color=YELLOW, stroke_width=4)
        target_num = Text(str(target_val), font_size=48, color=WHITE)
        target_num.move_to(target_circle.get_center())
        target_label = Text("Target", font_size=24, color=YELLOW)
        target_label.next_to(target_circle, UP, buff=0.1)
        target_group = VGroup(target_circle, target_num, target_label)
        target_group.move_to(UP * 2.0)
        # 3. Define Solution Elements (Indices 0 and 1 -> 2 + 7 = 9)
        sol_sq1 = squares[0]
        sol_sq2 = squares[1]
        # Plus sign between the first two squares
        plus_sign = Text("+", font_size=48, color=GREEN)
        # Position slightly above the gap between the two squares
        plus_sign.move_to((sol_sq1.get_center() + sol_sq2.get_center()) / 2 + UP * 0.8)
        # Lines connecting to target
        # Start from top of squares, meet at bottom of target
        line1 = Line(sol_sq1.get_top(), target_circle.get_bottom(), color=GREEN)
        line2 = Line(sol_sq2.get_top(), target_circle.get_bottom(), color=GREEN)
        # Equals sign near the target connection
        equals_sign = Text("=", font_size=36, color=GREEN)
        # Position it roughly where lines converge, slightly adjusted
        equals_sign.move_to(target_circle.get_bottom() + DOWN * 0.5)
        # Use a background rectangle for the equals sign to hide lines behind it? 
        # Or just place it. Placing is fine for simplicity.
        # ---------------------------------------------------------------------
        # ANIMATIONS
        # ---------------------------------------------------------------------
        # Buffer for narration start
        self.wait(0.5)
        # Narration: "Let's start by breaking down the problem statement. 
        # We are given an array of integers..."
        self.play(
            LaggedStart(
                *[Create(s) for s in squares],
                lag_ratio=0.15
            ),
            LaggedStart(
                *[Write(n) for n in nums],
                lag_ratio=0.15
            ),
            run_time=3.0
        )
        # Narration: "...and a specific target value."
        self.play(
            FadeIn(target_group, shift=DOWN),
            run_time=2.0
        )
        self.wait(0.5)
        # Narration: "Our goal is to identify exactly two numbers in that array..."
        # Glow the solution pair (2 and 7)
        self.play(
            sol_sq1.animate.set_fill(GREEN, opacity=0.3),
            sol_sq2.animate.set_fill(GREEN, opacity=0.3),
            run_time=1.5
        )
        # Narration: "...that add up to the target."
        # Show the math connection
        self.play(
            Write(plus_sign),
            run_time=1.0
        )
        self.play(
            Create(line1),
            Create(line2),
            FadeIn(equals_sign, shift=UP),
            run_time=2.0
        )
        # Final pause to fill approx 12.284s total
        self.wait(1.7)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 12.284
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
