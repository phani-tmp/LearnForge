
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
        # ---------------------------------------------------------
        # SETUP VISUALS
        # ---------------------------------------------------------
        # 1. Vector Representation (Column of numbers)
        # We simulate a 512-dim vector with top 3, ellipsis, bottom 1
        vector_box_group = VGroup()
        vector_nums_initial = VGroup()
        vector_nums_scaled = VGroup()
        # Configuration for the vector visual
        box_width = 1.8
        box_height = 0.8
        start_pos = UP * 2.0 + LEFT * 3.0
        gap = 0.0  # touching rectangles
        # Data: (Initial Value, Scaled Value, Is Ellipsis)
        # sqrt(512) approx 22.6. Scaling dummy values roughly by 20x for visual effect.
        data_points = [
            ("0.04", "0.91", False),
            ("-0.01", "-0.23", False),
            ("0.02", "0.45", False),
            ("...", "...", True),
            ("-0.05", "-1.13", False),
        ]
        for i, (init_val, scaled_val, is_ellipsis) in enumerate(data_points):
            current_pos = start_pos + DOWN * (i * (box_height + gap))
            if is_ellipsis:
                # Just text, no box
                dot_text = Text(init_val, font_size=36, color=WHITE).move_to(current_pos)
                # For ellipsis, initial and scaled are same visual, but we add to groups for transform consistency
                vector_nums_initial.add(dot_text)
                vector_nums_scaled.add(dot_text.copy()) 
            else:
                # Rectangle
                rect = Rectangle(width=box_width, height=box_height, color=BLUE, stroke_width=2)
                rect.move_to(current_pos)
                vector_box_group.add(rect)
                # Numbers
                # Initial: Grey/White
                txt_init = Text(init_val, font_size=28, color=GREY_B).move_to(current_pos)
                vector_nums_initial.add(txt_init)
                # Scaled: Yellow/Bright (The "Glow")
                txt_scaled = Text(scaled_val, font_size=28, color=YELLOW).move_to(current_pos)
                vector_nums_scaled.add(txt_scaled)
        # Group the initial state
        # Note: vector_box_group contains rects. vector_nums_initial contains text.
        full_vector_group = VGroup(vector_box_group, vector_nums_initial)
        # 2. Equation Text
        # "Embedding * sqrt(d_model)"
        # Using unicode square root for cleaner text
        eq_text = Text("Embedding * \u221A(d_model)", font_size=40, color=WHITE)
        eq_text.next_to(full_vector_group, RIGHT, buff=1.5)
        # 3. Tooltip
        tooltip_label = Text("Scaling for Gradient Stability", font_size=24, color=GREEN_C)
        tooltip_box = Rectangle(
            width=tooltip_label.width + 0.6, 
            height=tooltip_label.height + 0.4, 
            color=GREEN_C, 
            fill_color=BLACK, 
            fill_opacity=0.8
        )
        tooltip_group = VGroup(tooltip_box, tooltip_label)
        tooltip_group.next_to(eq_text, DOWN, buff=0.5)
        # ---------------------------------------------------------
        # ANIMATION SEQUENCE (Total approx 11.5s)
        # ---------------------------------------------------------
        # 1. Show the vector (0s -> 2.5s)
        # Narration: "There is a critical scaling step often missed."
        self.play(
            FadeIn(vector_box_group, shift=UP),
            Write(vector_nums_initial),
            run_time=1.5
        )
        self.wait(1.0)
        # 2. Show Equation (2.5s -> 4.5s)
        # Narration: "In the embedding layers, the authors multiply those weights..."
        self.play(Write(eq_text), run_time=1.5)
        self.wait(0.5)
        # 3. Scaling / Glow Effect (4.5s -> 6.5s)
        # Narration: "...by the square root of d-model..."
        # We transform the numbers to the scaled versions (brighter, larger values)
        # and make the boxes glow yellow momentarily or permanently.
        self.play(
            ReplacementTransform(vector_nums_initial, vector_nums_scaled),
            vector_box_group.animate.set_color(YELLOW),
            run_time=2.0
        )
        # 4. Tooltip explanation (6.5s -> 11.492s)
        # Narration: "...to stabilize gradients during the training process."
        self.play(FadeIn(tooltip_group, shift=UP), run_time=1.0)
        # Hold for the rest of the duration
        self.wait(3.992)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 11.492
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
