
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
                # Scene 5: Efficient Training: The FP8 Mixed Precision Framework and Quantization - Part 2
        divider = Line(UP * 4, DOWN * 4).set_color(GREY)
        # Labels
        label_bf16 = MathTex(r"\text{BF16: High Precision}").move_to(UL + DOWN * 0.5 + RIGHT * 1.5).scale(0.8).set_color(BLUE)
        label_fp8 = MathTex(r"\text{FP8: High Speed}").move_to(UR + DOWN * 0.5 + LEFT * 1.5).scale(0.8).set_color(GOLD)
        # Data Packet 1: BF16 (High Resolution)
        # A dense 10x10 grid of small squares
        bf16_packet = VGroup()
        for i in range(10):
            for j in range(10):
                square = Square(side_length=0.15)
                square.set_stroke(width=0.5, color=BLUE_E)
                # Gradient fill effect based on position
                square.set_fill(color=interpolate_color(BLUE, TEAL, (i+j)/20), opacity=1)
                square.move_to(np.array([i * 0.15, j * 0.15, 0]))
                bf16_packet.add(square)
        bf16_packet.center()
        bf16_packet.move_to(DL * 2 + RIGHT * 1.5) # Start bottom left
        bf16_text = MathTex(r"16\text{-bit}").scale(0.6).next_to(bf16_packet, DOWN)
        bf16_group = VGroup(bf16_packet, bf16_text)
        # Data Packet 2: FP8 (Low Resolution)
        # A sparse 5x5 grid of larger squares (same total physical area)
        fp8_packet = VGroup()
        for i in range(5):
            for j in range(5):
                square = Square(side_length=0.3)
                square.set_stroke(width=1, color=GOLD_E)
                square.set_fill(color=GOLD, opacity=1)
                square.move_to(np.array([i * 0.3, j * 0.3, 0]))
                fp8_packet.add(square)
        fp8_packet.center()
        fp8_packet.move_to(DR * 2 + LEFT * 1.5) # Start bottom right
        fp8_text = MathTex(r"8\text{-bit}").scale(0.6).next_to(fp8_packet, DOWN)
        fp8_group = VGroup(fp8_packet, fp8_text)
        # Animation Sequence
        # 1. Setup Split Screen
        self.play(
            Create(divider),
            Write(label_bf16),
            Write(label_fp8),
            run_time=2
        )
        # 2. Introduce the packets
        self.play(
            FadeIn(bf16_group, shift=UP),
            FadeIn(fp8_group, shift=UP),
            run_time=2
        )
        self.wait(0.5)
        # 3. The Race (Movement)
        # Target positions
        target_y = 2.5
        bf16_target = bf16_group.get_center() + UP * 5
        fp8_target = fp8_group.get_center() + UP * 5
        # FP8 moves 2x faster. 
        # We split the animation into two phases.
        # Phase 1: FP8 finishes its journey. BF16 reaches halfway.
        self.play(
            fp8_group.animate(rate_func=linear).shift(UP * 5),
            bf16_group.animate(rate_func=linear).shift(UP * 2.5),
            run_time=3
        )
        # 4. The Trade-off (Loss of Detail)
        # While BF16 finishes its journey slowly, FP8 degrades (quantization noise)
        # Create a "noisy" version of FP8 where colors are randomized to show error
        noisy_fp8_packet = VGroup()
        for i in range(5):
            for j in range(5):
                square = Square(side_length=0.3)
                square.set_stroke(width=1, color=RED_E)
                # Randomly pick colors to show "noise" or "blur"
                col = random.choice([GOLD, ORANGE, RED, YELLOW])
                square.set_fill(color=col, opacity=0.9)
                square.move_to(np.array([i * 0.3, j * 0.3, 0]))
                noisy_fp8_packet.add(square)
        noisy_fp8_packet.center().move_to(fp8_packet.get_center())
        noisy_fp8_text = MathTex(r"\text{Noise}").scale(0.6).set_color(RED).next_to(noisy_fp8_packet, DOWN)
        noisy_fp8_group = VGroup(noisy_fp8_packet, noisy_fp8_text)
        # Phase 2: BF16 finishes. FP8 transforms to noisy version.
        self.play(
            bf16_group.animate(rate_func=linear).shift(UP * 2.5),
            Transform(fp8_group, noisy_fp8_group),
            run_time=3
        )
        # 5. Conclusion / Explanation
        # Add explanatory text below the packets
        bf16_desc = MathTex(r"\text{Accurate but Slow}").scale(0.6).next_to(bf16_group, DOWN)
        fp8_desc = MathTex(r"\text{Fast but Noisy}").scale(0.6).set_color(RED).next_to(fp8_group, DOWN)
        self.play(
            Write(bf16_desc),
            Write(fp8_desc),
            run_time=2
        )
        # Quantization Equation to formalize the idea
        equation = MathTex(
            r"Q(x) = \text{round}\left(\frac{x}{S}\right) \cdot S"
        ).scale(0.8).move_to(DOWN * 3)
        self.play(
            Write(equation),
            run_time=2
        )
        self.wait(3)
        # Cleanup
        self.play(
            FadeOut(VGroup(divider, bf16_group, fp8_group, label_bf16, label_fp8, bf16_desc, fp8_desc, equation)),
            run_time=1.5
        )
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 20.804
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
