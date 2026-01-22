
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
        # --- SCENE SETUP & VISUALS ---
        # 1. Main Container: Multi-Head Attention Layer
        attention_box = Rectangle(width=11, height=6.5, color=BLUE, fill_opacity=0.1)
        box_label = Text("Multi-Head Attention", font_size=32, color=BLUE).next_to(attention_box, UP, buff=0.1)
        # 2. Input Tokens (Sequence of words)
        word_list = ["The", "cat", "sat", "on", "the", "mat"]
        tokens = VGroup()
        for word in word_list:
            # Text for the word
            t = Text(word, font_size=28, weight=BOLD)
            # Box representing the token embedding/vector
            # Replaced RoundedRectangle with Rectangle to strictly follow allowed shapes
            bg = Rectangle(
                width=t.width + 0.5,
                height=t.height + 0.4,
                color=WHITE,
                stroke_width=2,
                fill_color=BLACK,
                fill_opacity=1
            )
            token_grp = VGroup(bg, t)
            tokens.add(token_grp)
        # Arrange tokens horizontally at the bottom of the attention box
        tokens.arrange(RIGHT, buff=0.4)
        tokens.move_to(attention_box.get_bottom() + UP * 1.5)
        # --- ANIMATION SEQUENCE ---
        # [00:00 - 03:50] Intro: Show Box and Words Entering
        self.play(
            Create(attention_box),
            Write(box_label),
            run_time=1.5
        )
        self.play(
            FadeIn(tokens, shift=UP * 0.8),
            run_time=2.0
        )
        # [03:50 - 05:50] Step 1: Query Generation (Focus on "sat")
        focus_idx = 2
        focus_token = tokens[focus_idx]
        # Highlight the query token
        focus_rect = focus_token[0].copy().set_color(YELLOW).set_stroke(width=6)
        self.play(
            Create(focus_rect),
            focus_token[1].animate.set_color(YELLOW),
            run_time=2.0
        )
        # [05:50 - 08:50] Step 2: Calculate Attention Scores
        # Draw lines from "sat" to all other tokens
        weights = [0.1, 0.9, 0.0, 0.2, 0.1, 0.7]
        lines = VGroup()
        start_point = focus_token.get_top()
        for i, token in enumerate(tokens):
            if i == focus_idx: continue # Skip self-loop
            end_point = token.get_top()
            weight = weights[i]
            # Determine visual style based on weight
            if weight >= 0.5:
                col = YELLOW
                width = 6 * weight + 2 # Thicker for high attention
                alpha = 0.9
            else:
                col = WHITE
                width = 2
                alpha = 0.3
            # Create connection line
            line = Line(start_point, end_point, color=col, stroke_width=width)
            line.set_opacity(alpha)
            lines.add(line)
        self.play(Create(lines), run_time=3.0)
        self.wait(1)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 16.532
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
