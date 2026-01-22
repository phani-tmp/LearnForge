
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
                # ---------------------------------------------------------------------
        # SCENE SETUP & ASSETS
        # ---------------------------------------------------------------------
        # 1. The Compressed Capsule (Latent Vector)
        # Represents the heavy memory compressed into a smaller footprint
        capsule_body = RoundedRectangle(
            corner_radius=0.4, 
            height=1.2, 
            width=3.5, 
            fill_color=BLUE, 
            fill_opacity=0.6, 
            stroke_color=BLUE_A
        )
        capsule_text = MathTex(r"\mathbf{c}_{latent}", color=WHITE, font_size=36)
        capsule_group = VGroup(capsule_body, capsule_text).move_to(ORIGIN)
        # 2. The RoPE Tag (Rotary Positional Embedding)
        # Represents the decoupled positional info (small vector)
        rope_bg = Rectangle(
            height=1.2, 
            width=1.0, 
            fill_color=GOLD, 
            fill_opacity=0.8, 
            stroke_color=YELLOW
        )
        # Using a circular arrow to represent "Rotary" and text
        rope_symbol = MathTex(r"\circlearrowleft", color=BLACK, font_size=24).shift(UP * 0.25)
        rope_label = MathTex(r"\text{RoPE}", color=BLACK, font_size=20).next_to(rope_symbol, DOWN, buff=0.1)
        rope_tag = VGroup(rope_bg, rope_symbol, rope_label)
        # Position RoPE initially away to show it's separate
        rope_tag.move_to(UP * 2 + RIGHT * 3)
        rope_tag.scale(0.8) # Make it visually smaller/efficient
        # 3. Abstract "Words" (Tokens)
        # Simple squares representing data that needs ordering
        token_1 = Square(side_length=0.6, fill_color=TEAL_C, fill_opacity=0.8, stroke_width=2)
        token_2 = Square(side_length=0.6, fill_color=TEAL_D, fill_opacity=0.8, stroke_width=2)
        token_3 = Square(side_length=0.6, fill_color=TEAL_E, fill_opacity=0.8, stroke_width=2)
        # Initial disordered positions
        token_1.move_to(DL * 2 + LEFT * 0.5)
        token_2.move_to(DOWN * 2.5 + RIGHT * 1.5)
        token_3.move_to(DL * 1.5 + RIGHT * 0.2)
        tokens = VGroup(token_1, token_2, token_3)
        # 4. Indices (1, 2, 3)
        index_1 = MathTex("1", color=WHITE, font_size=24).next_to(token_1, DOWN, buff=0.1)
        index_2 = MathTex("2", color=WHITE, font_size=24).next_to(token_2, DOWN, buff=0.1)
        index_3 = MathTex("3", color=WHITE, font_size=24).next_to(token_3, DOWN, buff=0.1)
        indices = VGroup(index_1, index_2, index_3) # Initially attached to disordered tokens
        # ---------------------------------------------------------------------
        # ANIMATION SCRIPT (~20.4 seconds)
        # ---------------------------------------------------------------------
        # [00:00 - 00:04] Intro: Focus on the compressed capsule
        # "There is one specific detail the model keeps separate to ensure accuracy..."
        self.play(
            FadeIn(capsule_group, shift=UP),
            run_time=2,
            rate_func=smooth
        )
        self.wait(1)
        # Zoom effect (Scaling up slightly to focus)
        self.play(
            capsule_group.animate.scale(1.1),
            run_time=1,
            rate_func=linear
        )
        # [00:04 - 00:09] Introduce RoPE
        # "...the positioning information, known as RoPE."
        self.play(
            Create(rope_tag),
            run_time=1.5,
            rate_func=smooth
        )
        # "DeepSeek-V3 uses a decoupled strategy..."
        # Move RoPE next to capsule to show "Attachment" without "Merging"
        target_rope_pos = capsule_body.get_right() + RIGHT * 0.6
        connection_line = Line(
            start=capsule_body.get_right(), 
            end=target_rope_pos + LEFT * 0.4, # Connect to edge of RoPE
            color=GREY, 
            stroke_width=2
        )
        self.play(
            rope_tag.animate.move_to(target_rope_pos),
            capsule_group.animate.shift(LEFT * 0.5), # Center the pair slightly
            run_time=2,
            rate_func=smooth
        )
        self.play(Create(connection_line), run_time=0.5)
        # [00:09 - 00:14] The problem (Disordered words)
        # "...where the rotary embeddings are kept in a separate, small vector."
        # Show disordered tokens appearing below
        self.play(
            FadeIn(tokens, shift=UP * 0.2),
            run_time=1.5
        )
        # Add a "Confusion" indicator (question marks)
        q_marks = VGroup(
            MathTex("?", color=RED).next_to(token_1, UP, buff=0.1),
            MathTex("?", color=RED).next_to(token_2, UP, buff=0.1),
            MathTex("?", color=RED).next_to(token_3, UP, buff=0.1)
        )
        self.play(Write(q_marks), run_time=1)
        self.wait(0.5)
        # [00:14 - 00:20.4] The Solution (Ordering via RoPE)
        # "This ensures the model knows exactly 'where' words are..."
        # 1. RoPE activates (Glow)
        rope_glow = rope_bg.copy().set_color(YELLOW_A).set_opacity(0.5)
        self.play(
            Transform(rope_glow, rope_bg.copy().scale(1.2).set_opacity(0)),
            FadeOut(q_marks),
            run_time=1,
            rate_func=linear
        )
        self.remove(rope_glow)
        # 2. Organize tokens into a row (1, 2, 3)
        # Target positions for sorted tokens
        start_x = -1.5
        spacing = 1.5
        y_pos = -2.0
        target_t1 = token_1.copy().move_to(RIGHT * start_x + UP * y_pos)
        target_t2 = token_2.copy().move_to(RIGHT * (start_x + spacing) + UP * y_pos)
        target_t3 = token_3.copy().move_to(RIGHT * (start_x + spacing * 2) + UP * y_pos)
        # Create final indices at target locations
        final_idx_1 = MathTex("1", color=YELLOW).next_to(target_t1, DOWN)
        final_idx_2 = MathTex("2", color=YELLOW).next_to(target_t2, DOWN)
        final_idx_3 = MathTex("3", color=YELLOW).next_to(target_t3, DOWN)
        final_indices = VGroup(final_idx_1, final_idx_2, final_idx_3)
        # Animate sorting
        self.play(
            Transform(token_1, target_t1),
            Transform(token_2, target_t2),
            Transform(token_3, target_t3),
            run_time=2,
            rate_func=smooth
        )
        # 3. Reveal indices to confirm order
        # "...without bloating the compressed memory."
        self.play(
            Write(final_indices),
            run_time=1.5,
            rate_func=smooth
        )
        # Final visual cue: A bracket linking RoPE to the indices to show causality
        causal_arrow = Arrow(
            start=rope_tag.get_bottom(),
            end=final_indices.get_top() + UP * 0.5,
            color=YELLOW,
            stroke_width=2,
            max_tip_length_to_length_ratio=0.1
        )
        self.play(GrowArrow(causal_arrow), run_time=1)
        self.wait(2) # Pad to reach ~20.4s total
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 20.396
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
