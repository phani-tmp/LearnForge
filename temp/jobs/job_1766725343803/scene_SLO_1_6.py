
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
                # Scene 1: Introduction to DeepSeek-V3: High Performance at Low Cost - Part 6
        # Duration: ~22.5 seconds
        # 1. VISUALIZATION OF PRECISION (FP32 vs FP8)
        # We represent high precision numbers (FP32) as long strings of decimals.
        # We transform them into short decimals (FP8) to visualize "fewer decimals".
        # Create High Precision Numbers (Blue)
        # Using raw strings for LaTeX
        val1_long = MathTex(r"0.1562938471", color=BLUE).move_to(UP * 2 + LEFT * 3)
        val2_long = MathTex(r"-1.892018374", color=BLUE).move_to(UP * 1 + LEFT * 3)
        val3_long = MathTex(r"2.7182818284", color=BLUE).move_to(LEFT * 3)
        val4_long = MathTex(r"-0.432190875", color=BLUE).move_to(DOWN * 1 + LEFT * 3)
        high_prec_group = VGroup(val1_long, val2_long, val3_long, val4_long)
        high_prec_label = Text("FP32 (32-bit)", font_size=24, color=BLUE).next_to(high_prec_group, UP)
        # Create Low Precision Numbers (Yellow)
        val1_short = MathTex(r"0.15", color=YELLOW).move_to(val1_long.get_center())
        val2_short = MathTex(r"-1.9", color=YELLOW).move_to(val2_long.get_center())
        val3_short = MathTex(r"2.7", color=YELLOW).move_to(val3_long.get_center())
        val4_short = MathTex(r"-0.4", color=YELLOW).move_to(val4_long.get_center())
        low_prec_group = VGroup(val1_short, val2_short, val3_short, val4_short)
        low_prec_label = Text("FP8 (8-bit)", font_size=24, color=YELLOW).next_to(high_prec_group, UP)
        # 2. MEMORY VISUALIZATION
        # A bar representing memory usage shrinking
        mem_bar_outline = Rectangle(width=4, height=0.5, color=WHITE).move_to(RIGHT * 3 + UP * 1.5)
        mem_bar_fill_full = Rectangle(width=4, height=0.5, color=RED, fill_opacity=0.8).move_to(mem_bar_outline.get_center())
        mem_bar_fill_small = Rectangle(width=1, height=0.5, color=GREEN, fill_opacity=0.8).align_to(mem_bar_outline, LEFT)
        mem_label = Text("Memory Load", font_size=20).next_to(mem_bar_outline, UP)
        # 3. HARDWARE / SPEEDOMETER
        # Representing the H800 GPU Cluster
        gpu_frame = RoundedRectangle(corner_radius=0.2, width=5, height=3, color=GREY).move_to(RIGHT * 3 + DOWN * 1)
        gpu_text = Text("NVIDIA H800 Cluster", font_size=24, color=WHITE).next_to(gpu_frame, DOWN)
        # Internal cores of GPU
        cores = VGroup()
        for i in range(2):
            for j in range(4):
                core = Square(side_length=0.5, color=TEAL, fill_opacity=0.5)
                core.move_to(gpu_frame.get_center() + UP * (0.5 - i) + LEFT * (1.5 - j))
                cores.add(core)
        # Speedometer construction
        gauge_arc = Arc(radius=0.8, start_angle=PI, angle=-PI, color=WHITE).move_to(gpu_frame.get_top() + UP * 0.2)
        needle_pivot = gauge_arc.get_bottom() + UP * 0.8 # Center of arc
        needle = Line(start=needle_pivot, end=needle_pivot + UL * 0.7, color=RED, stroke_width=4)
        speed_label = Text("Speed", font_size=16).next_to(gauge_arc, UP, buff=0.1)
        # ANIMATION SEQUENCE
        # Phase 1: Show High Precision Math (FP32)
        self.play(
            Write(high_prec_group),
            FadeIn(high_prec_label),
            Create(mem_bar_outline),
            FadeIn(mem_bar_fill_full),
            Write(mem_label),
            run_time=3,
            rate_func=smooth
        )
        self.wait(1)
        # Phase 2: Transform to Low Precision (FP8) and Shrink Memory
        # "Imagine doing complex math, but instead of using 10 decimal places..."
        # "...you use fewer decimals but calculate twice as fast."
        self.play(
            ReplacementTransform(high_prec_group, low_prec_group),
            ReplacementTransform(high_prec_label, low_prec_label),
            Transform(mem_bar_fill_full, mem_bar_fill_small),
            run_time=4,
            rate_func=smooth
        )
        # Phase 3: Introduce Hardware and Speed
        # "They optimized the hardware to handle this lower precision..."
        self.play(
            FadeIn(gpu_frame),
            FadeIn(cores),
            Write(gpu_text),
            Create(gauge_arc),
            Create(needle),
            Write(speed_label),
            run_time=3,
            rate_func=linear
        )
        # Phase 4: Speed Spike and Processing
        # "...sped up the training process significantly."
        # Rotate needle to max speed (RIGHT)
        target_needle = Line(start=needle_pivot, end=needle_pivot + UR * 0.7, color=RED, stroke_width=4)
        # Create data stream (bits moving through cores)
        data_stream = VGroup()
        for k in range(12):
            bit = MathTex("1" if k % 2 == 0 else "0", font_size=20, color=GREEN)
            bit.move_to(gpu_frame.get_left() + LEFT * 1)
            # Random initial offsets for natural flow
            bit.shift(RIGHT * (k * 0.5)) 
            data_stream.add(bit)
        # Animation: Needle moves, Cores flash, Data flows
        self.play(
            Transform(needle, target_needle),
            cores.animate.set_color(GREEN), # Cores activate
            run_time=2,
            rate_func=smooth
        )
        # Continuous flow simulation for the remaining time
        # We move the data stream through the GPU
        self.play(
            data_stream.animate.shift(RIGHT * 8),
            Wiggle(needle, scale_value=1.1, rotation_angle=0.1 * PI), # Needle vibrates at max speed
            Flash(cores, color=WHITE, flash_radius=1.5, num_lines=10), # Processing flashes
            run_time=5,
            rate_func=linear
        )
        self.wait(2)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 22.484
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
