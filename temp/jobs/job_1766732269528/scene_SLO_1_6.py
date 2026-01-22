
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
                # Scene 1: Introduction to DeepSeek-V3: Defining the 671B Parameter Mixture-of-Experts Model - Part 6
        # VISUAL PLAN:
        # 1. Title: "Multi-Token Prediction (MTP)"
        # 2. Top half: Standard Autoregressive generation. Shows "The" -> "cat" -> "sat" appearing sequentially.
        # 3. Bottom half: DeepSeek-V3 MTP. Shows "The" -> then "cat", "sat", "on" appearing simultaneously (ghosted).
        # 4. Chess analogy: Arcs connecting the MTP tokens to represent "planning ahead".
        def create_token_box(text, color=BLUE, opacity=1.0):
            box = RoundedRectangle(corner_radius=0.1, height=0.8, width=1.5, color=color, fill_opacity=0.2 * opacity)
            label = Text(text, font_size=24, color=WHITE).move_to(box.get_center())
            if opacity < 1.0:
                label.set_opacity(opacity)
                box.set_stroke(opacity=opacity)
            return VGroup(box, label)
        # Title
        title = Text("Multi-Token Prediction (MTP)", font_size=40, color=YELLOW).to_edge(UP)
        self.play(Write(title), run_time=1)
        self.wait(0.5)
        # --- SECTION 1: STANDARD MODEL (Sequential) ---
        # Narration: "Instead of just guessing the very next word..."
        std_label = Text("Standard Training", font_size=28, color=GREY_B).to_edge(LEFT).shift(UP * 1.5)
        std_math = MathTex(r"P(w_{t} | w_{<t})", font_size=32, color=BLUE).next_to(std_label, DOWN)
        self.play(FadeIn(std_label, shift=RIGHT), Write(std_math), run_time=1.5)
        # Standard Sequence
        start_pos_std = LEFT * 3 + UP * 0.5
        token_texts_std = ["The", "cat", "sat"]
        std_tokens = VGroup()
        # Create first token
        t1 = create_token_box(token_texts_std[0], color=BLUE)
        t1.move_to(start_pos_std)
        self.play(FadeIn(t1, scale=0.8), run_time=0.5)
        std_tokens.add(t1)
        # Sequential generation
        for i in range(1, 3):
            arrow = Arrow(start=std_tokens[-1].get_right(), end=std_tokens[-1].get_right() + RIGHT * 1.0, color=GREY, buff=0.1)
            new_token = create_token_box(token_texts_std[i], color=BLUE)
            new_token.next_to(arrow, RIGHT)
            self.play(
                Create(arrow),
                FadeIn(new_token, shift=LEFT),
                run_time=1.0, 
                rate_func=linear
            )
            std_tokens.add(new_token)
            self.wait(0.2)
        self.wait(1)
        # --- SECTION 2: DEEPSEEK-V3 (MTP) ---
        # Narration: "...DeepSeek-V3 was trained to predict several future tokens at once at each step."
        mtp_label = Text("DeepSeek-V3 (MTP)", font_size=28, color=TEAL).to_edge(LEFT).shift(DOWN * 1.0)
        mtp_math = MathTex(r"P(w_{t}, w_{t+1} \dots | w_{<t})", font_size=32, color=TEAL).next_to(mtp_label, DOWN)
        self.play(FadeIn(mtp_label, shift=RIGHT), Write(mtp_math), run_time=1.5)
        # MTP Sequence Setup
        start_pos_mtp = LEFT * 3 + DOWN * 2.0
        mtp_tokens = VGroup()
        # Input Token
        input_token = create_token_box("The", color=TEAL)
        input_token.move_to(start_pos_mtp)
        self.play(FadeIn(input_token, scale=0.8), run_time=0.5)
        # Prediction Tokens (Simultaneous)
        # We want to show that from "The", it predicts "cat", "sat", "on" all at once
        # We will place them to the right, but connect them all back to "The" (or a hidden state above "The")
        pred_texts = ["cat", "sat", "on"]
        predictions = VGroup()
        arrows_mtp = VGroup()
        for i, txt in enumerate(pred_texts):
            # Main token is solid, future tokens are ghosted
            opacity = 1.0 if i == 0 else 0.5
            color = TEAL if i == 0 else TEAL_B
            tok = create_token_box(txt, color=color, opacity=opacity)
            # Position sequentially to the right
            tok.move_to(start_pos_mtp + RIGHT * (2.5 * (i + 1)))
            predictions.add(tok)
            # Arrow from Input to Token (Arc to show "planning")
            # Using MathTex for labels on arrows
            if i == 0:
                arr = Arrow(input_token.get_right(), tok.get_left(), color=TEAL, buff=0.1)
            else:
                # Arced arrow jumping over
                arr = CurvedArrow(input_token.get_top(), tok.get_top(), color=TEAL_B, angle=-TAU/6)
                arr.set_stroke(opacity=0.5)
            arrows_mtp.add(arr)
        # Narration: "Predict several future tokens at once..."
        # Animate appearance simultaneously
        self.play(
            LaggedStart(
                Create(arrows_mtp),
                FadeIn(predictions, shift=UP * 0.2),
                lag_ratio=0.1
            ),
            run_time=2.0
        )
        # --- SECTION 3: LOGIC & REASONING (Chess Analogy) ---
        # Narration: "This forces the model to 'plan ahead'... like a chess player..."
        # Highlight the future tokens
        future_tokens = VGroup(predictions[1], predictions[2])
        future_arrows = VGroup(arrows_mtp[1], arrows_mtp[2])
        # Create a "Thinking" bracket or visual indicator
        brace = Brace(predictions, DOWN, color=YELLOW)
        brace_text = brace.get_text("Causal Chain Planning").scale(0.6)
        self.play(
            future_tokens.animate.set_opacity(1),
            future_arrows.animate.set_stroke(opacity=1),
            GrowFromCenter(brace),
            Write(brace_text),
            run_time=2.0
        )
        # Visualizing "Stronger Logic"
        # Transform the math equation to emphasize the joint probability
        new_mtp_math = MathTex(r"\text{Logic} \uparrow \Rightarrow P(w_{t:t+k} | w_{<t})", font_size=36, color=GOLD)
        new_mtp_math.move_to(mtp_math.get_center())
        self.play(
            ReplacementTransform(mtp_math, new_mtp_math),
            Flash(predictions, color=GOLD, line_length=0.2),
            run_time=1.5
        )
        # Final hold for narration
        self.wait(4)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 25.436
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
