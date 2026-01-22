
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
                # ==============================================================================
        # SCENE CONFIGURATION
        # ==============================================================================
        # Colors
        COLOR_STANDARD = GREY
        COLOR_MTP = TEAL
        COLOR_FUTURE_1 = BLUE
        COLOR_FUTURE_2 = BLUE_D
        COLOR_FOG = GREY_D
        # Timing constants (Total ~31s)
        T_FOG_CLEAR = 3.0
        T_TRANSITION = 1.5
        T_SPLIT_SETUP = 2.0
        T_PREDICTION = 6.0
        T_CHESS_SETUP = 2.0
        T_CHESS_MOVE = 6.0
        T_HOLD = 10.672 # Remaining buffer distributed
        # ==============================================================================
        # PART 1: THE FOGGY PATH (Metaphor)
        # ==============================================================================
        # Create footsteps (Ellipses representing steps)
        # Path curves slightly from DL to UR
        step1 = Ellipse(width=1.5, height=0.8, color=COLOR_FUTURE_1, fill_opacity=0.5).move_to(DL * 2 + LEFT)
        step2 = Ellipse(width=1.5, height=0.8, color=COLOR_FUTURE_1, fill_opacity=0.5).move_to(DL * 0.5)
        step3 = Ellipse(width=1.5, height=0.8, color=COLOR_FUTURE_1, fill_opacity=0.5).move_to(UR * 1 + RIGHT)
        step4 = Ellipse(width=1.5, height=0.8, color=COLOR_FUTURE_1, fill_opacity=0.5).move_to(UR * 2.5 + RIGHT * 2)
        footsteps = VGroup(step1, step2, step3, step4)
        # Fog layer (Rectangle covering the screen)
        fog = Rectangle(width=16, height=10, color=COLOR_FOG, fill_opacity=0.9).set_z_index(10)
        # Init scene with fog
        self.add(footsteps, fog)
        # Narration: "The foggy path clears up..."
        self.play(
            fog.animate.set_fill(opacity=0.0),
            run_time=T_FOG_CLEAR,
            rate_func=linear
        )
        # Narration: "...revealing 3 or 4 glowing footsteps ahead simultaneously."
        self.play(
            LaggedStart(
                *[step.animate.set_color(YELLOW).set_fill(opacity=0.8) for step in footsteps],
                lag_ratio=0.3
            ),
            run_time=2.0,
            rate_func=smooth
        )
        self.wait(1)
        # Transition to Split Screen
        self.play(
            FadeOut(footsteps),
            FadeOut(fog),
            run_time=T_TRANSITION
        )
        # ==============================================================================
        # PART 2: SPLIT SCREEN COMPARISON (Standard vs MTP)
        # ==============================================================================
        # Layout
        divider = Line(UP * 3.5, DOWN * 3.5, color=WHITE)
        # LEFT SIDE: Standard Model
        left_title = Text("Standard Model", font_size=36, color=COLOR_STANDARD).move_to(UP * 3 + LEFT * 3.5)
        # Standard Visuals
        std_input_box = Square(side_length=1.0, color=COLOR_STANDARD).move_to(LEFT * 5)
        std_input_label = MathTex(r"w_t").move_to(std_input_box.get_center())
        std_arrow = Arrow(start=LEFT * 4.4, end=LEFT * 2.6, color=COLOR_STANDARD)
        std_output_box = Square(side_length=1.0, color=COLOR_STANDARD, fill_opacity=0.2).move_to(LEFT * 2)
        std_output_label = MathTex(r"w_{t+1}").move_to(std_output_box.get_center())
        left_group = VGroup(left_title, std_input_box, std_input_label, std_arrow, std_output_box, std_output_label)
        # RIGHT SIDE: DeepSeek-V3
        right_title = Text("DeepSeek-V3 (MTP)", font_size=36, color=COLOR_MTP).move_to(UP * 3 + RIGHT * 3.5)
        # MTP Visuals
        mtp_input_box = Square(side_length=1.0, color=COLOR_MTP).move_to(RIGHT * 2)
        mtp_input_label = MathTex(r"w_t").move_to(mtp_input_box.get_center())
        mtp_arrow = Arrow(start=RIGHT * 2.6, end=RIGHT * 4.4, color=COLOR_MTP)
        # The Ghost Chain
        # Main prediction
        mtp_out1 = Square(side_length=1.0, color=COLOR_MTP, fill_opacity=0.8).move_to(RIGHT * 5)
        mtp_lbl1 = MathTex(r"w_{t+1}").move_to(mtp_out1.get_center()).scale(0.8)
        # Ghost 1
        mtp_out2 = Square(side_length=0.9, color=COLOR_FUTURE_1, fill_opacity=0.5).next_to(mtp_out1, RIGHT, buff=0.2)
        mtp_lbl2 = MathTex(r"w_{t+2}").move_to(mtp_out2.get_center()).scale(0.7)
        # Ghost 2
        mtp_out3 = Square(side_length=0.8, color=COLOR_FUTURE_2, fill_opacity=0.2).next_to(mtp_out2, RIGHT, buff=0.2)
        mtp_lbl3 = MathTex(r"w_{t+3}").move_to(mtp_out3.get_center()).scale(0.6)
        right_group = VGroup(right_title, mtp_input_box, mtp_input_label, mtp_arrow)
        chain_group = VGroup(mtp_out1, mtp_lbl1, mtp_out2, mtp_lbl2, mtp_out3, mtp_lbl3)
        # Animation Sequence
        self.play(Create(divider), Write(left_title), Write(right_title), run_time=T_SPLIT_SETUP)
        # Draw base structures
        self.play(
            Create(VGroup(std_input_box, std_input_label, std_arrow, std_output_box, std_output_label)),
            Create(right_group),
            run_time=2.0
        )
        # Narration: "...predict the next word, AND the word after that..."
        # Animate the ghost chain appearing
        self.play(
            FadeIn(mtp_out1, shift=LEFT),
            FadeIn(mtp_lbl1, shift=LEFT),
            run_time=0.8
        )
        self.play(
            FadeIn(mtp_out2, shift=LEFT),
            FadeIn(mtp_lbl2, shift=LEFT),
            run_time=0.8
        )
        self.play(
            FadeIn(mtp_out3, shift=LEFT),
            FadeIn(mtp_lbl3, shift=LEFT),
            run_time=0.8
        )
        # Emphasize the connection
        brace = Brace(chain_group, DOWN, color=YELLOW)
        brace_text = Text("Multi-Token Loss", font_size=24, color=YELLOW).next_to(brace, DOWN)
        self.play(Create(brace), Write(brace_text))
        self.wait(2)
        # Clean up for Chess Analogy
        self.play(
            FadeOut(left_group),
            FadeOut(right_group),
            FadeOut(chain_group),
            FadeOut(brace),
            FadeOut(brace_text),
            FadeOut(divider),
            run_time=T_TRANSITION
        )
        # ==============================================================================
        # PART 3: CHESS ANALOGY
        # ==============================================================================
        # Chessboard Grid (3x3 subsection)
        grid = NumberPlane(
            x_range=[-1.5, 1.5, 1],
            y_range=[-1.5, 1.5, 1],
            background_line_style={
                "stroke_color": TEAL,
                "stroke_width": 2,
                "stroke_opacity": 0.5
            }
        ).scale(2)
        # The "Piece" (A circle representing the player/model)
        piece = Circle(radius=0.3, color=YELLOW, fill_opacity=1).move_to(grid.c2p(-1, -1))
        # The Moves (Arrows)
        # Move 1: (-1, -1) to (-1, 0)
        move1 = Arrow(start=grid.c2p(-1, -1), end=grid.c2p(-1, 0), color=WHITE, buff=0.1)
        # Move 2: (-1, 0) to (0, 0)
        move2 = Arrow(start=grid.c2p(-1, 0), end=grid.c2p(0, 0), color=COLOR_FUTURE_1, buff=0.1)
        # Move 3: (0, 0) to (0, 1)
        move3 = Arrow(start=grid.c2p(0, 0), end=grid.c2p(0, 1), color=COLOR_FUTURE_2, buff=0.1)
        move_group = VGroup(move1, move2, move3)
        # Text
        analogy_text = Text("Planning 3 Steps Ahead", font_size=40).to_edge(UP)
        self.play(Create(grid), FadeIn(piece), Write(analogy_text), run_time=T_CHESS_SETUP)
        # Narration: "...lock in their plan for the next three moves."
        # Show moves appearing sequentially but staying
        self.play(GrowArrow(move1), run_time=1.0)
        self.play(GrowArrow(move2), run_time=1.0)
        self.play(GrowArrow(move3), run_time=1.0)
        # Highlight the whole path
        path_highlight = VGroup(move1, move2, move3)
        self.play(
            path_highlight.animate.set_color(YELLOW).set_stroke(width=8),
            run_time=1.5,
            rate_func=smooth
        )
        # Final Equation overlay to tie it back to math
        math_overlay = MathTex(r"\mathcal{L}_{MTP} = \sum_{k=1}^{3} \log P(w_{t+k} | w_{1:t})")
        math_overlay.bg = SurroundingRectangle(math_overlay, fill_color=BLACK, fill_opacity=0.8, buff=0.2)
        math_overlay_group = VGroup(math_overlay.bg, math_overlay)
        self.play(FadeIn(math_overlay_group), run_time=2.0)
        # Final wait to hit exactly ~31.172s
        # Current accumulated time is approx: 3 + 2 + 1 + 1.5 + 2 + 2 + 2.4 + 2 + 1.5 + 2 + 3 + 1.5 + 2 = ~26s
        self.wait(5.172)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 31.172
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
