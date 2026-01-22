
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
        # SECTION 1: The Tensor Grid & FP8 Intro (0s - 8s)
        # ---------------------------------------------------------
        # Create a visual representation of a weight tensor (Grid)
        rows, cols = 8, 12
        square_size = 0.4
        grid_squares = VGroup()
        for i in range(rows):
            for j in range(cols):
                sq = Square(side_length=square_size)
                sq.set_stroke(width=1, color=GREY)
                sq.set_fill(BLUE_E, opacity=0.5)
                sq.move_to(np.array([j * square_size, -i * square_size, 0]))
                grid_squares.add(sq)
        grid_squares.move_to(ORIGIN)
        # Title text
        title = MathTex(r"\text{FP8 Mixed Precision Training}")
        title.to_edge(UP)
        # Narration: "To train such a massive beast efficiently..."
        self.play(
            FadeIn(grid_squares, shift=UP),
            Write(title),
            run_time=2
        )
        # Label for 8-bit
        bit_label = MathTex(r"\text{8-bit Data}")
        bit_label.next_to(grid_squares, DOWN)
        self.play(FadeIn(bit_label), run_time=1)
        self.wait(1)
        # ---------------------------------------------------------
        # SECTION 2: Fine-grained Quantization (8s - 16s)
        # ---------------------------------------------------------
        # Narration: "...they used fine-grained quantization—adjusting the scale for small groups..."
        # Highlight a specific "tile" (simulating 1x128, visually 1x12 here for clarity)
        # We grab one row
        target_row_index = 3
        start_idx = target_row_index * cols
        end_idx = start_idx + cols
        # Create a VGroup for the tile to be highlighted
        tile_squares = VGroup(*[grid_squares[k] for k in range(start_idx, end_idx)])
        # Dim the rest of the grid
        self.play(
            grid_squares.animate.set_opacity(0.2),
            tile_squares.animate.set_stroke(YELLOW, width=3).set_fill(TEAL, opacity=0.8),
            FadeOut(bit_label),
            run_time=2
        )
        # Isolate the tile
        tile_copy = tile_squares.copy()
        # Transform grid to background or fade out, bring tile to center
        self.play(
            FadeOut(grid_squares),
            tile_copy.animate.scale(1.5).move_to(ORIGIN),
            run_time=1.5
        )
        # Add Quantization details
        tile_label = MathTex(r"\text{Tile } (1 \times 128)")
        tile_label.next_to(tile_copy, UP)
        scaling_factor = MathTex(r"\times \text{Scale Factor}")
        scaling_factor.next_to(tile_copy, RIGHT)
        scaling_factor.set_color(YELLOW)
        self.play(
            Write(tile_label),
            Write(scaling_factor),
            run_time=1.5
        )
        # Animate values inside changing (represented by color shifts) to show dynamic scaling
        self.play(
            tile_copy.animate.set_fill(BLUE, opacity=1),
            run_time=1
        )
        self.wait(1)
        # ---------------------------------------------------------
        # SECTION 3: BF16 vs FP8 Comparison (16s - 27s)
        # ---------------------------------------------------------
        # Clean up
        self.play(
            FadeOut(tile_copy),
            FadeOut(tile_label),
            FadeOut(scaling_factor),
            FadeOut(title),
            run_time=1
        )
        # Setup Race Track
        # BF16 = Brain Float 16 (16 bits) -> Larger, Slower
        # FP8 = Float 8 (8 bits) -> Smaller, Faster
        track_line = Line(LEFT * 6, RIGHT * 6)
        track_line.shift(UP * 0.5)
        bf16_label = MathTex(r"\text{BF16 (16-bit)}")
        bf16_label.move_to(LEFT * 5 + UP * 2)
        fp8_label = MathTex(r"\text{FP8 (8-bit)}")
        fp8_label.move_to(LEFT * 5 + DOWN * 1)
        # Objects
        bf16_box = Rectangle(width=2, height=1, color=RED, fill_opacity=0.5)
        bf16_box.next_to(bf16_label, RIGHT)
        fp8_box = Rectangle(width=1, height=0.5, color=GREEN, fill_opacity=0.5) # Half size visually
        fp8_box.next_to(fp8_label, RIGHT)
        # Memory Bars (Vertical)
        mem_axis = Line(DOWN*3, UP*0, color=WHITE).move_to(RIGHT * 4)
        mem_label = Text("Memory Usage", font_size=24).next_to(mem_axis, UP)
        bar_bf16 = Rectangle(width=0.5, height=2.0, color=RED, fill_opacity=0.8)
        bar_bf16.move_to(mem_axis.get_bottom() + UP * 1 + LEFT * 0.5)
        bar_fp8 = Rectangle(width=0.5, height=1.0, color=GREEN, fill_opacity=0.8)
        bar_fp8.move_to(mem_axis.get_bottom() + UP * 0.5 + RIGHT * 0.5)
        group_setup = VGroup(bf16_label, fp8_label, bf16_box, fp8_box, mem_axis, mem_label, bar_bf16, bar_fp8)
        self.play(Create(group_setup), run_time=1.5)
        # Animation: Processing Speed
        # BF16 moves slow, FP8 moves fast
        # Define paths
        path_bf16 = Line(bf16_box.get_center(), bf16_box.get_center() + RIGHT * 6)
        path_fp8 = Line(fp8_box.get_center(), fp8_box.get_center() + RIGHT * 6)
        # Narration: "...cutting memory usage in half."
        self.play(
            MoveAlongPath(bf16_box, path_bf16, rate_func=linear, run_time=4),
            MoveAlongPath(fp8_box, path_fp8, rate_func=linear, run_time=2), # Twice as fast
        )
        # Flash the FP8 memory bar to emphasize savings
        self.play(
            Flash(bar_fp8, color=GREEN, line_length=0.2),
            bar_fp8.animate.set_stroke(YELLOW, width=3),
            run_time=1
        )
        # Final Text Overlay
        final_text = Text("2x Speed / 0.5x Memory", font_size=36, color=YELLOW)
        final_text.move_to(RIGHT * 4 + UP * 2)
        self.play(Write(final_text), run_time=1)
        self.wait(2)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 27.236
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
