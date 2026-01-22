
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
        # PHASE 1: THE THREE PILLARS (Summary View)
        # Duration: ~6 seconds
        # ---------------------------------------------------------
        # Pillar 1: Tile Quantization
        # Visual: A 2x2 grid representing tiles
        p1_grid = VGroup(*[
            Square(side_length=0.4, fill_opacity=0.5, fill_color=BLUE, stroke_color=WHITE, stroke_width=1)
            for _ in range(4)
        ]).arrange_in_grid(2, 2, buff=0)
        p1_text = Text("Tile Quantization", font_size=20, color=BLUE_A).next_to(p1_grid, DOWN)
        pillar_1 = VGroup(p1_grid, p1_text)
        # Pillar 2: Mixed Precision
        # Visual: FP8 <-> FP32 equation
        p2_math = MathTex(r"\text{FP8} \leftrightarrow \text{FP32}", color=YELLOW).scale(0.8)
        p2_text = Text("Mixed Precision", font_size=20, color=YELLOW_A).next_to(p2_math, DOWN)
        pillar_2 = VGroup(p2_math, p2_text)
        # Pillar 3: CUDA Promotion
        # Visual: An arrow moving up indicating promotion/speed
        p3_arrow = Arrow(start=DOWN, end=UP, color=GREEN, buff=0).scale(0.6)
        p3_text = Text("CUDA Promotion", font_size=20, color=GREEN_A).next_to(p3_arrow, DOWN)
        pillar_3 = VGroup(p3_arrow, p3_text)
        # Arrange pillars
        pillars = VGroup(pillar_1, pillar_2, pillar_3).arrange(RIGHT, buff=1.5)
        # Animation: Show Pillars
        self.play(
            LaggedStart(
                FadeIn(pillar_1, shift=UP),
                FadeIn(pillar_2, shift=UP),
                FadeIn(pillar_3, shift=UP),
                lag_ratio=0.3
            ),
            run_time=2.0
        )
        # Narration Sync: "Combining fine-grained quantization..."
        # Highlight the synergy
        synergy_rect = RoundedRectangle(corner_radius=0.2, width=10, height=2.5, color=TEAL)
        synergy_text = Text("High-Precision Accumulation Strategy", font_size=24, color=TEAL).next_to(synergy_rect, UP)
        self.play(
            Create(synergy_rect),
            Write(synergy_text),
            run_time=1.5
        )
        self.wait(2.0)
        # Transition to Graph
        self.play(
            FadeOut(pillars),
            FadeOut(synergy_rect),
            FadeOut(synergy_text),
            run_time=1.0
        )
        # ---------------------------------------------------------
        # PHASE 2: TRAINING LOSS GRAPH
        # Duration: ~6 seconds
        # ---------------------------------------------------------
        # Setup Axes
        ax = Axes(
            x_range=[0, 10, 1],
            y_range=[0, 6, 1],
            x_length=8,
            y_length=4.5,
            axis_config={"color": GREY, "include_tip": False},
            tips=False
        ).to_edge(DOWN).shift(UP*0.5)
        labels = ax.get_axis_labels(x_label="Training Steps", y_label="Loss")
        # Define curve: Smooth exponential decay, absolutely no spikes
        # y = 5 * e^(-0.4x) + 0.5
        curve = ax.plot(lambda x: 5 * np.exp(-0.4 * x) + 0.5, color=GREEN, stroke_width=4)
        # Annotations
        spike_free_label = MathTex(r"\text{Zero Loss Spikes}", color=GREEN).move_to(ax.c2p(5, 4))
        check_mark = Text("✔", color=GREEN).next_to(spike_free_label, RIGHT)
        self.play(Create(ax), Write(labels), run_time=1.5)
        # Draw curve smoothly
        self.play(Create(curve), run_time=2.5, rate_func=linear)
        # Show label
        self.play(
            FadeIn(spike_free_label, shift=DOWN),
            FadeIn(check_mark, shift=LEFT),
            run_time=1.0
        )
        self.wait(1.0)
        # Transition out
        self.play(
            FadeOut(VGroup(ax, labels, curve, spike_free_label, check_mark)),
            run_time=1.0
        )
        # ---------------------------------------------------------
        # PHASE 3: LOGO ASSEMBLY (TILES)
        # Duration: ~6 seconds
        # ---------------------------------------------------------
        # Logic: Create a grid of small squares that transform into the logo
        # 1. Create a cloud of "tiny tiles"
        tiles = VGroup()
        rows, cols = 10, 20
        for i in range(rows):
            for j in range(cols):
                # Randomize positions slightly for "assembling" effect later
                tile = Square(side_length=0.1, fill_color=TEAL, fill_opacity=0.8, stroke_width=0)
                # Position in a scattered cloud initially
                x_pos = (j - cols/2) * 0.3 + np.random.uniform(-0.2, 0.2)
                y_pos = (i - rows/2) * 0.3 + np.random.uniform(-0.2, 0.2)
                tile.move_to([x_pos, y_pos, 0])
                tiles.add(tile)
        self.play(FadeIn(tiles, scale=0.5), run_time=1.0)
        # 2. The Target Logo (Text representation)
        logo_text = MathTex(r"\text{DeepSeek-V3}", font_size=80)
        logo_text.set_color_by_gradient(BLUE, TEAL, GREEN)
        # 3. "Smarter Math" text
        math_tagline = Text("Smarter Math", font_size=36, font="sans-serif", color=WHITE)
        math_tagline.next_to(logo_text, DOWN, buff=0.5)
        # 4. Transform tiles into the logo
        # We use ReplacementTransform to simulate the tiles merging into the text
        self.play(
            ReplacementTransform(tiles, logo_text),
            run_time=2.5,
            rate_func=smooth
        )
        # 5. Final flourish
        self.play(
            Write(math_tagline),
            Flash(logo_text, color=GOLD, line_length=0.5, num_lines=12),
            run_time=1.5
        )
        self.wait(1.0)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 18.716
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
