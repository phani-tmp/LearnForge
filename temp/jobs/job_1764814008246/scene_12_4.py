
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
        # 1. SETUP OBJECTS
        # ----------------
        # The normalized vector from the previous step
        # Initial state: Blue, center-left
        vector_start = Arrow(start=DOWN, end=UP, color=BLUE, buff=0, stroke_width=8)
        vector_label = Text("Normalized Input", font_size=24, color=BLUE).next_to(vector_start, DOWN)
        # Group for easier manipulation
        vector_group = VGroup(vector_start, vector_label)
        vector_group.move_to(LEFT * 2)
        # Learnable Parameters Text
        # Using Text objects as requested (No LaTeX)
        gamma_label = Text("γ Scale", font_size=40, color=TEAL)
        beta_label = Text("β Shift", font_size=40, color=GREEN)
        # Position parameters relative to the vector
        gamma_label.next_to(vector_start, LEFT, buff=1.5)
        beta_label.next_to(vector_start, RIGHT, buff=1.5)
        # Next Layer box (destination)
        next_layer_box = Rectangle(height=4, width=3, color=WHITE, fill_opacity=0.1)
        next_layer_text = Text("Next Layer", font_size=24).move_to(next_layer_box.get_center())
        next_layer_group = VGroup(next_layer_box, next_layer_text)
        next_layer_group.to_edge(RIGHT)
        # 2. ANIMATION SEQUENCE
        # ---------------------
        # [00:00 - 00:02] Intro: Show Normalized Vector
        self.play(FadeIn(vector_group), run_time=1.5)
        self.wait(0.5)
        # [00:02 - 00:05] Introduce Gamma and Beta
        # Narration: "To ensure the model retains flexibility... gamma for scaling and beta for shifting."
        self.play(
            Write(gamma_label),
            Write(beta_label),
            run_time=2.0
        )
        self.wait(1.0)
        # [00:05 - 00:09] Apply Gamma (Scaling)
        # Visual: Flash Gamma, stretch vector
        self.play(Indicate(gamma_label, color=WHITE, scale_factor=1.2), run_time=1.0)
        # Create target for scaling (Stretch vertically, change color)
        # We scale about the center to simulate variance scaling
        scaled_vec = vector_start.copy().scale(1.5).set_color(TEAL)
        self.play(
            Transform(vector_start, scaled_vec),
            vector_label.animate.next_to(scaled_vec, DOWN),
            run_time=2.0
        )
        self.wait(0.5)
        # [00:09 - 00:13] Apply Beta (Shifting)
        # Visual: Flash Beta, move vector UP
        # Narration: "...undo the normalization if the raw data distribution..."
        self.play(Indicate(beta_label, color=WHITE, scale_factor=1.2), run_time=1.0)
        # Create target for shifting (Move Up, change color)
        shifted_vec = vector_start.copy().shift(UP * 1.5).set_color(GREEN)
        self.play(
            Transform(vector_start, shifted_vec),
            vector_label.animate.next_to(shifted_vec, DOWN),
            run_time=2.0
        )
        # [00:13 - 00:16] Output to Next Layer
        # Narration: "...important for that specific layer."
        # Clean up labels
        self.play(
            FadeOut(gamma_label),
            FadeOut(beta_label),
            FadeIn(next_layer_group),
            run_time=1.0
        )
        # Transform label to "Output"
        final_label = Text("Output", font_size=24, color=GREEN).next_to(vector_start, DOWN)
        self.play(ReplacementTransform(vector_label, final_label), run_time=0.5)
        # Move vector into the next layer box
        final_group = VGroup(vector_start, final_label)
        self.play(
            final_group.animate.move_to(next_layer_box.get_center()),
            run_time=1.5
        )
        # Final pause to hit ~16.22s total
        self.wait(0.72)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 16.22
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
