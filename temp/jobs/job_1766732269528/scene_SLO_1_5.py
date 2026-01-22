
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
        # SETTINGS & SETUP
        # ---------------------------------------------------------
        # Narration: "Speed and memory are critical. DeepSeek-V3 retains the Multi-Head Latent Attention..."
        # Colors
        COLOR_KV = BLUE
        COLOR_LATENT = YELLOW
        COLOR_BAD = RED
        COLOR_GOOD = GREEN
        # ---------------------------------------------------------
        # PHASE 1: THE STANDARD KV CACHE (The Problem)
        # ---------------------------------------------------------
        # Create a large matrix representation of the KV Cache
        # Using a grid of small squares to represent memory blocks
        rows, cols = 8, 12
        kv_squares = VGroup(*[
            Square(side_length=0.3).set_fill(COLOR_KV, opacity=0.5).set_stroke(COLOR_KV, width=1)
            for _ in range(rows * cols)
        ])
        kv_squares.arrange_in_grid(rows=rows, cols=cols, buff=0.05)
        kv_label = MathTex(r"\mathbf{KV}_{\text{Cache}}", color=COLOR_KV).next_to(kv_squares, UP)
        mem_label = Text("High Memory Footprint", font_size=24, color=GREY).next_to(kv_squares, DOWN)
        # Animation: Fade in the large block
        self.play(
            FadeIn(kv_squares, shift=UP),
            Write(kv_label),
            run_time=2,
            rate_func=smooth
        )
        self.play(FadeIn(mem_label), run_time=1)
        self.wait(2)
        # ---------------------------------------------------------
        # PHASE 2: COMPRESSION (MLA)
        # ---------------------------------------------------------
        # Narration: "...compresses the Key-Value cache into a much smaller, low-rank latent vector."
        # Define the compressed latent vector (thin, dense)
        # Visually represents a low-rank projection
        latent_height = rows * 0.3 + (rows-1)*0.05 # Match height roughly
        latent_vector = Rectangle(
            height=3.0, 
            width=0.8, 
            fill_color=COLOR_LATENT, 
            fill_opacity=0.9, 
            stroke_color=GOLD
        ).move_to(kv_squares.get_center())
        # Add internal lines to make it look like a vector
        vector_lines = VGroup(*[
            Line(
                start=latent_vector.get_corner(UL) + DOWN * i * 0.3,
                end=latent_vector.get_corner(UR) + DOWN * i * 0.3,
                color=BLACK,
                stroke_width=1
            )
            for i in range(1, 10)
        ])
        latent_group = VGroup(latent_vector, vector_lines)
        latent_label = MathTex(r"\mathbf{c}_{KV}", color=COLOR_LATENT).next_to(latent_group, UP)
        compression_text = Text("Low-Rank Compression", font_size=24, color=COLOR_LATENT).next_to(latent_group, DOWN)
        # Animation: Compress the large grid into the thin vector
        self.play(
            ReplacementTransform(kv_squares, latent_group),
            ReplacementTransform(kv_label, latent_label),
            ReplacementTransform(mem_label, compression_text),
            run_time=2.5,
            rate_func=smooth
        )
        self.wait(1)
        # ---------------------------------------------------------
        # PHASE 3: EXPANSION / PROCESSING
        # ---------------------------------------------------------
        # Narration: "This allows the model to handle very long conversations..."
        # Visual: Show temporary expansion for calculation, then return to compressed state
        # Create a "Ghost" grid to represent reconstruction during compute
        ghost_grid = VGroup(*[
            Square(side_length=0.3).set_fill(BLUE_E, opacity=0.2).set_stroke(BLUE_E, width=1)
            for _ in range(rows * cols)
        ])
        ghost_grid.arrange_in_grid(rows=rows, cols=cols, buff=0.05).move_to(latent_group.get_center())
        arrows = VGroup(*[
            Arrow(start=latent_group.get_right(), end=latent_group.get_right() + RIGHT*2, color=WHITE),
            Arrow(start=latent_group.get_left(), end=latent_group.get_left() + LEFT*2, color=WHITE)
        ])
        process_label = MathTex(r"\text{Compute}", font_size=30).next_to(latent_group, UP, buff=1.0)
        # Expand out
        self.play(
            FadeIn(ghost_grid),
            Create(arrows),
            Write(process_label),
            run_time=1.5
        )
        self.wait(1)
        # Collapse back (showing that we don't KEEP the expanded memory)
        self.play(
            FadeOut(ghost_grid),
            FadeOut(arrows),
            FadeOut(process_label),
            run_time=1.5
        )
        # ---------------------------------------------------------
        # PHASE 4: COMPARISON BAR CHART
        # ---------------------------------------------------------
        # Narration: "...making inference significantly faster and cheaper."
        # Move MLA vector to the right to make room for comparison
        mla_final_pos = RIGHT * 3
        self.play(
            latent_group.animate.move_to(mla_final_pos),
            latent_label.animate.next_to(mla_final_pos, UP),
            FadeOut(compression_text),
            run_time=1.5
        )
        # Create the comparison chart elements
        # Axis
        axes_line = Line(start=LEFT*5 + DOWN*2, end=RIGHT*5 + DOWN*2, color=WHITE)
        # Standard Attention Bar (Huge)
        bar_std = Rectangle(width=2, height=5, fill_color=COLOR_BAD, fill_opacity=0.8).move_to(LEFT * 3 + UP * 0.5)
        bar_std.align_to(axes_line, DOWN)
        label_std = Text("Standard KV", font_size=24).next_to(bar_std, DOWN)
        val_std = MathTex(r"\times 1", font_size=30).next_to(bar_std, UP)
        # MLA Bar (Tiny - reused latent group visual conceptually, but made into a bar)
        bar_mla = Rectangle(width=2, height=0.5, fill_color=COLOR_GOOD, fill_opacity=0.8).move_to(mla_final_pos)
        bar_mla.align_to(axes_line, DOWN)
        label_mla = Text("MLA (DeepSeek)", font_size=24).next_to(bar_mla, DOWN)
        # MLA is significantly smaller (e.g., 5-10% of standard depending on config)
        val_mla = MathTex(r"\approx \frac{1}{10}", font_size=30).next_to(bar_mla, UP)
        # Transform the floating latent vector into the bar on the chart
        self.play(
            Create(axes_line),
            GrowFromEdge(bar_std, DOWN),
            Write(label_std),
            Write(val_std),
            ReplacementTransform(latent_group, bar_mla),
            ReplacementTransform(latent_label, val_mla),
            Write(label_mla),
            run_time=2,
            rate_func=smooth
        )
        # Final emphasis
        highlight_box = SurroundingRectangle(VGroup(bar_mla, val_mla), color=YELLOW, buff=0.2)
        self.play(Create(highlight_box), run_time=1)
        self.wait(3) # Fill remaining time to reach ~26s
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 26.684
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
