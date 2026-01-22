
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
        # SETUP: VISUAL CONSTANTS & LAYOUT
        # ---------------------------------------------------------
        # Colors
        COLOR_STD = BLUE
        COLOR_SPEC = GREEN
        COLOR_GHOST = TEAL
        # Dimensions
        LANE_START_X = -6
        LANE_END_X = 6
        LANE_Y_STD = 1.5
        LANE_Y_SPEC = -1.0
        TOKEN_WIDTH = 0.8
        TOKEN_HEIGHT = 0.5
        TOKEN_SPACING = 0.9
        # ---------------------------------------------------------
        # PHASE 1: SETUP THE RACE TRACK (0-5s)
        # ---------------------------------------------------------
        # Lane 1: Standard Decoding
        label_std = Text("Standard Decoding", font_size=24, color=COLOR_STD).move_to(UP * 2.5 + LEFT * 4)
        line_std = Line(start=[LANE_START_X, LANE_Y_STD, 0], end=[LANE_END_X, LANE_Y_STD, 0], color=GREY)
        head_std = Triangle(color=COLOR_STD, fill_opacity=1).scale(0.2).rotate(-90*DEGREES)
        head_std.move_to([LANE_START_X, LANE_Y_STD + 0.5, 0])
        # Lane 2: Speculative Decoding
        label_spec = Text("Speculative Decoding (MTP)", font_size=24, color=COLOR_SPEC).move_to(UP * 0 + LEFT * 4)
        line_spec = Line(start=[LANE_START_X, LANE_Y_SPEC, 0], end=[LANE_END_X, LANE_Y_SPEC, 0], color=GREY)
        head_spec = Triangle(color=COLOR_SPEC, fill_opacity=1).scale(0.2).rotate(-90*DEGREES)
        head_spec.move_to([LANE_START_X, LANE_Y_SPEC + 0.5, 0])
        # Grouping for initial fade in
        track_group = VGroup(label_std, line_std, head_std, label_spec, line_spec, head_spec)
        self.play(FadeIn(track_group), run_time=2)
        self.wait(1)
        # ---------------------------------------------------------
        # PHASE 2: THE RACE (5-23s)
        # ---------------------------------------------------------
        # Narration: "Modules... repurposed for Speculative Decoding..."
        # Logic: Lane 1 generates 1 token/sec. Lane 2 generates 3 tokens/sec (draft+verify).
        total_tokens = 12
        # --- Lane 1 Animation (Standard) ---
        # A sequence of creating a block, then moving the head
        std_animations = []
        std_tokens = VGroup()
        for i in range(total_tokens):
            # Position
            x_pos = LANE_START_X + (i * TOKEN_SPACING) + (TOKEN_WIDTH/2)
            # Token Object
            token = Rectangle(width=TOKEN_WIDTH, height=TOKEN_HEIGHT, color=COLOR_STD, fill_opacity=0.5)
            token.move_to([x_pos, LANE_Y_STD + (TOKEN_HEIGHT/2) + 0.1, 0])
            std_tokens.add(token)
            # Animation Step: Appear -> Move Head
            step_anim = AnimationGroup(
                FadeIn(token, run_time=0.2),
                head_std.animate(run_time=0.8, rate_func=linear).move_to([x_pos + TOKEN_SPACING/2, LANE_Y_STD + 0.5, 0]),
                lag_ratio=0.5
            )
            std_animations.append(step_anim)
        # Compile Lane 1 Sequence
        lane1_sequence = Succession(*std_animations)
        # --- Lane 2 Animation (Speculative) ---
        # Generates chunks of 3. 
        # 1. Draft (Ghost appearance)
        # 2. Validate (Head jumps, Ghosts turn solid)
        spec_animations = []
        spec_tokens = VGroup()
        chunk_size = 3
        num_chunks = total_tokens // chunk_size
        for chunk_idx in range(num_chunks):
            # Create the 3 ghost tokens
            ghost_group = VGroup()
            target_x_head = 0 # Placeholder
            for j in range(chunk_size):
                global_idx = (chunk_idx * chunk_size) + j
                x_pos = LANE_START_X + (global_idx * TOKEN_SPACING) + (TOKEN_WIDTH/2)
                # Ghost Token (Dashed or low opacity)
                token = Rectangle(width=TOKEN_WIDTH, height=TOKEN_HEIGHT, color=COLOR_GHOST, fill_opacity=0.2)
                token.move_to([x_pos, LANE_Y_SPEC + (TOKEN_HEIGHT/2) + 0.1, 0])
                ghost_group.add(token)
                spec_tokens.add(token)
                # Update where head should land
                target_x_head = x_pos + TOKEN_SPACING/2
            # Step 1: Draft (Show Ghosts)
            draft_text = MathTex(r"\text{Drafting...}", font_size=20, color=COLOR_GHOST).next_to(head_spec, UP)
            step_draft = AnimationGroup(
                FadeIn(ghost_group, run_time=0.5),
                Write(draft_text, run_time=0.3),
                lag_ratio=0
            )
            # Step 2: Validate (Head Jumps + Solidify + Remove Text)
            # Change color to GREEN and opacity to 0.8
            step_validate = AnimationGroup(
                head_spec.animate(run_time=0.5, rate_func=smooth).move_to([target_x_head, LANE_Y_SPEC + 0.5, 0]),
                ghost_group.animate(run_time=0.5).set_color(COLOR_SPEC).set_fill(opacity=0.8),
                FadeOut(draft_text, run_time=0.2),
                lag_ratio=0
            )
            # Add pause to simulate "processing" vs "generation"
            # Speculative is fast, so the whole sequence is short.
            spec_animations.append(Succession(step_draft, step_validate))
        # Compile Lane 2 Sequence
        lane2_sequence = Succession(*spec_animations)
        # --- EXECUTE RACE ---
        # Lane 1 takes approx 12s. Lane 2 takes approx 4-5s.
        self.play(
            AnimationGroup(
                lane1_sequence,
                lane2_sequence,
                lag_ratio=0
            )
        )
        # Narration point: "Much faster..."
        # Show Speedup Math
        speed_math = MathTex(r"\text{Speedup} \approx 3\times", color=YELLOW).next_to(head_spec, RIGHT)
        self.play(Write(speed_math))
        self.wait(2) # Let the viewer absorb the difference (Lane 1 might still be finishing or just finished)
        # ---------------------------------------------------------
        # PHASE 3: CONCLUSION & LOGO (23-30s)
        # ---------------------------------------------------------
        # Clear scene
        all_objects = VGroup(track_group, std_tokens, spec_tokens, speed_math)
        self.play(FadeOut(all_objects), run_time=1)
        # Final Logo Construction
        logo_text = Text("DeepSeek-V3", font_size=60, weight=BOLD, color=BLUE)
        subtitle_math = MathTex(r"\text{Multi-Token Prediction Objective}", font_size=36, color=GREY)
        subtitle_math.next_to(logo_text, DOWN)
        # Visual flair for logo
        underline = Line(start=logo_text.get_corner(DL), end=logo_text.get_corner(DR), color=TEAL).shift(DOWN*0.1)
        final_group = VGroup(logo_text, subtitle_math, underline)
        self.play(
            FadeIn(logo_text, shift=UP),
            Create(underline),
            run_time=1.5
        )
        self.play(Write(subtitle_math), run_time=1.5)
        self.wait(3)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 30.236
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
