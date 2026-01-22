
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
                # ---------------------------------------------------------
        # SECTION 1: Standard Prediction (The Old Way)
        # Narration: "DeepSeek-V3 also trains differently using Multi-Token Prediction. 
        # Most AIs learn by guessing the very next word, one at a time."
        # ---------------------------------------------------------
        # Title / Equation for Standard Model
        std_eq = MathTex(
            r"P(w_{t+1} | \text{context})",
            color=BLUE
        ).to_edge(UP, buff=1.0)
        # Visualization of standard typing: One box/word at a time
        std_sentence_str = "Most AIs guess one token".split()
        std_tokens = VGroup(*[
            Text(word, font="Consolas", font_size=36) for word in std_sentence_str
        ]).arrange(RIGHT, buff=0.2)
        std_tokens.move_to(ORIGIN)
        # Create boxes around tokens to represent processing units
        std_boxes = VGroup(*[
            SurroundingRectangle(token, color=GREY, buff=0.1) 
            for token in std_tokens
        ])
        self.play(Write(std_eq), run_time=1.5)
        self.wait(0.5)
        # Animate one by one
        for i, (token, box) in enumerate(zip(std_tokens, std_boxes)):
            self.play(
                FadeIn(box, scale=0.8),
                Write(token),
                run_time=0.4,
                rate_func=linear
            )
            # Highlight current prediction
            self.play(box.animate.set_stroke(BLUE, 3), run_time=0.2)
            self.play(box.animate.set_stroke(GREY, 1), run_time=0.2)
        self.wait(1)
        # Clear standard visualization
        self.play(
            FadeOut(std_tokens),
            FadeOut(std_boxes),
            ReplacementTransform(std_eq, std_eq.copy().set_opacity(0)) # Placeholder for transform
        )
        # ---------------------------------------------------------
        # SECTION 2: Multi-Token Prediction (The DeepSeek Way)
        # Narration: "DeepSeek is trained to look further ahead, predicting several 
        # future words in the sentence simultaneously."
        # ---------------------------------------------------------
        # New Equation for MTP
        mtp_eq = MathTex(
            r"P(w_{t+1}, w_{t+2}, \dots, w_{t+n} | \text{context})",
            color=TEAL
        ).to_edge(UP, buff=1.0)
        self.play(Transform(std_eq, mtp_eq), run_time=1.5)
        # Visualization: Ghost Text
        ds_sentence_str = "DeepSeek plans logic ahead".split()
        ds_tokens = VGroup(*[
            Text(word, font="Consolas", font_size=36) for word in ds_sentence_str
        ]).arrange(RIGHT, buff=0.2)
        ds_tokens.move_to(ORIGIN)
        # Logic: Current word is White. Next 2 words are Ghost (Grey/Transparent).
        # Step 1: "DeepSeek" (White) + "plans" (Ghost) + "logic" (Ghost)
        # Initial State
        ds_tokens[0].set_opacity(1).set_color(TEAL) # "DeepSeek"
        ds_tokens[1].set_opacity(0.3).set_color(TEAL_B) # "plans"
        ds_tokens[2].set_opacity(0.3).set_color(TEAL_B) # "logic"
        ds_tokens[3].set_opacity(0) # "ahead" (invisible yet)
        # Show initial state
        self.play(FadeIn(ds_tokens[0]), FadeIn(ds_tokens[1]), FadeIn(ds_tokens[2]), run_time=1)
        # Animate the "Solidification" wave
        # "plans" becomes solid, "logic" stays ghost, "ahead" appears as ghost
        self.play(
            ds_tokens[1].animate.set_opacity(1).set_color(WHITE), # Solidify next
            ds_tokens[2].animate.set_opacity(0.5), # Highlight next ghost
            ds_tokens[3].animate.set_opacity(0.3).set_color(TEAL_B), # New ghost appears
            run_time=1.5,
            rate_func=smooth
        )
        # "logic" becomes solid, "ahead" becomes stronger ghost
        self.play(
            ds_tokens[2].animate.set_opacity(1).set_color(WHITE),
            ds_tokens[3].animate.set_opacity(0.5),
            run_time=1.5,
            rate_func=smooth
        )
        # "ahead" becomes solid
        self.play(
            ds_tokens[3].animate.set_opacity(1).set_color(WHITE),
            run_time=1.0,
            rate_func=smooth
        )
        self.wait(1)
        # ---------------------------------------------------------
        # SECTION 3: Chess Analogy
        # Narration: "It’s like a chess master planning three moves ahead instead of just 
        # reacting to the board. This forces the model to understand logic, not just patterns."
        # ---------------------------------------------------------
        # Transition
        self.play(
            FadeOut(ds_tokens),
            FadeOut(std_eq), # Actually mtp_eq now due to transform
            run_time=1
        )
        # Create Chess Board Grid (5x5 for simplicity)
        rows, cols = 5, 5
        grid = VGroup()
        squares = [] # To access by index
        for r in range(rows):
            for c in range(cols):
                color = GREY_D if (r + c) % 2 == 0 else BLACK
                sq = Square(side_length=0.8, fill_color=color, fill_opacity=1, stroke_width=1, stroke_color=GREY)
                sq.move_to(np.array([c - 2, 2 - r, 0]) * 0.8)
                grid.add(sq)
                squares.append(sq) # flattened list
        grid.move_to(ORIGIN)
        # Logic Path: Start -> Move 1 -> Move 2 -> Move 3
        # Indices in flattened list (5x5 = 0 to 24)
        # Start at bottom left area, move towards top right
        path_indices = [20, 15, 16, 11] # A knight-like or zig-zag path
        path_highlights = VGroup()
        arrows = VGroup()
        for i in range(len(path_indices)):
            sq_index = path_indices[i]
            # Highlight Square
            hl = Square(side_length=0.8).move_to(squares[sq_index].get_center())
            hl.set_stroke(GOLD, 4)
            hl.set_fill(YELLOW, 0.3)
            path_highlights.add(hl)
            # Arrow to next (if not last)
            if i < len(path_indices) - 1:
                next_index = path_indices[i+1]
                start = squares[sq_index].get_center()
                end = squares[next_index].get_center()
                arr = Arrow(start, end, buff=0.1, color=GOLD, max_tip_length_to_length_ratio=0.3)
                arrows.add(arr)
        # Animation sequence
        self.play(FadeIn(grid), run_time=1)
        # Show "Current State" (First square)
        self.play(Create(path_highlights[0]), run_time=0.5)
        # Show "Planning Ahead" (The rest of the path appearing simultaneously/quickly)
        # This represents MTP seeing the future tokens
        future_moves = VGroup(path_highlights[1:], arrows)
        self.play(
            FadeIn(future_moves, lag_ratio=0.1),
            run_time=1.5,
            rate_func=smooth
        )
        # Label
        logic_label = MathTex(r"\text{Global Logic Planning}", color=GOLD).next_to(grid, DOWN)
        self.play(Write(logic_label), run_time=1)
        self.wait(2)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 24.836
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
