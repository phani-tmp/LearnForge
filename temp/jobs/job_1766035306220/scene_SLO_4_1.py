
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

class MyScene(MovingCameraScene):
    def construct(self):
        # NO HEADER - Handled by UI
        
        # Main Content
        # 1. Setup Scene Elements
        # Transformer Block with Glow Effect
        block_center = LEFT * 3
        t_block = Rectangle(height=3.5, width=3.0, color=BLUE, fill_color=BLUE_E, fill_opacity=0.5)
        t_block.move_to(block_center)
        # Simulated glow using layered strokes with decreasing opacity
        glow_1 = Rectangle(height=3.6, width=3.1, color=BLUE_A, stroke_width=2, stroke_opacity=0.5).move_to(block_center)
        glow_2 = Rectangle(height=3.7, width=3.2, color=BLUE_A, stroke_width=1, stroke_opacity=0.3).move_to(block_center)
        t_group = VGroup(glow_2, glow_1, t_block)
        t_label = Text("Transformer\nBlock", font_size=24, color=WHITE).move_to(block_center)
        # KV Cache Banks (Storage)
        # Placed to the right to show output/side-effect storage
        k_bank = Rectangle(height=5, width=1.2, color=GREY_B).move_to(RIGHT * 1.5)
        v_bank = Rectangle(height=5, width=1.2, color=GREY_B).move_to(RIGHT * 3.5)
        k_label = Text("Key Cache", font_size=20).next_to(k_bank, UP)
        v_label = Text("Value Cache", font_size=20).next_to(v_bank, UP)
        cache_group = VGroup(k_bank, v_bank, k_label, v_label)
        # 2. Initial Animation (Setup) - 2 Seconds
        self.play(
            FadeIn(t_group),
            Write(t_label),
            Create(cache_group),
            run_time=2
        )
        # 3. Token Stream & Cache Filling - 8 Seconds
        # ValueTracker to control the fill level of the cache memory
        fill_tracker = ValueTracker(0.0)
        # Dynamic Fill Bars: These grow and change color based on fill_tracker
        def get_fill(bank, val):
            # Map value 0-100 to height 0-4.8
            height = (val / 100.0) * 4.8
            if height < 0.01: height = 0.01
            # Color transition: Blue -> Green -> Yellow -> Red
            # This visualizes "Memory Saturation"
            c_val = val / 100.0
            if c_val < 0.33:
                col = interpolate_color(BLUE, GREEN, c_val * 3)
            elif c_val < 0.66:
                col = interpolate_color(GREEN, YELLOW, (c_val - 0.33) * 3)
            else:
                col = interpolate_color(YELLOW, RED, (c_val - 0.66) * 3)
            rect = Rectangle(height=height, width=1.0, stroke_width=0, fill_color=col, fill_opacity=0.8)
            # Align to bottom of bank
            rect.move_to(bank.get_bottom() + UP * (height / 2 + 0.1))
            return rect
        # always_redraw ensures the bars update every frame
        k_fill = always_redraw(lambda: get_fill(k_bank, fill_tracker.get_value()))
        v_fill = always_redraw(lambda: get_fill(v_bank, fill_tracker.get_value()))
        self.add(k_fill, v_fill)
        # Token Stream Animation
        # Tokens move from left into the Transformer block
        start_pos = LEFT * 7
        end_pos = block_center
        token_anims = []
        # Create a sequence of tokens entering
        for i in range(15):
            tok = Square(side_length=0.3, color=YELLOW, fill_opacity=1)
            tok.move_to(start_pos)
            # Animation chain: Appear -> Move to Block -> Disappear (consumed)
            anim = Succession(
                FadeIn(tok, run_time=0.1),
                MoveAlongPath(tok, Line(start_pos, end_pos), run_time=1.5, rate_func=linear),
                FadeOut(tok, run_time=0.1)
            )
            token_anims.append(anim)
        # Run token stream and cache filling simultaneously
        self.play(
            LaggedStart(*token_anims, lag_ratio=0.3),
            fill_tracker.animate.set_value(100),
            run_time=8,
            rate_func=linear
        )
        # 4. Saturation & Warning - 2 Seconds
        # Banks turn RED (handled by always_redraw), emphasize with border color change
        warning_text = Text("Standard KV Cache:\nHigh Memory Footprint", font_size=32, color=RED)
        warning_text.next_to(cache_group, DOWN, buff=0.5)
        self.play(
            k_bank.animate.set_stroke(RED, 6),
            v_bank.animate.set_stroke(RED, 6),
            Write(warning_text),
            run_time=2
        )
        # 5. H800 Reference - 2 Seconds
        # Specific hardware reference per narration
        h800_label = Text("H800 GPU Memory Bottleneck", font_size=24, color=ORANGE)
        h800_label.next_to(warning_text, DOWN)
        self.play(FadeIn(h800_label), run_time=2)
        # 6. Final Pause - 3.6 Seconds
        # Completes the ~17.6s requirement
        self.wait(3.6)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 17.636
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
