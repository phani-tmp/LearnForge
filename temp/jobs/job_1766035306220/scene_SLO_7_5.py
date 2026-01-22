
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
        # Scene 7: Final Attention Score Calculation and Output Projection (W_O) - Part 5
        # 1. Setup Compressed Vector c_KV
        # Represents the compressed Key-Value information
        c_kv_rect = Rectangle(height=2.0, width=0.6, color=YELLOW, fill_color=YELLOW, fill_opacity=0.6)
        c_kv_text = MarkupText("c<sub>KV</sub>", font_size=28, color=BLACK).move_to(c_kv_rect)
        c_kv_group = VGroup(c_kv_rect, c_kv_text).shift(LEFT * 4)
        # 2. Setup Ghostly Up-Projection Matrices
        # These matrices (W_UK, W_UV) theoretically reconstruct the heads
        w_uk_rect = Rectangle(height=2.5, width=1.5, color=BLUE, fill_color=BLUE, fill_opacity=0.2, stroke_opacity=0.4)
        w_uk_label = MarkupText("W<sub>UK</sub>", font_size=32, color=BLUE).move_to(w_uk_rect)
        w_uk_group = VGroup(w_uk_rect, w_uk_label).shift(LEFT * 1 + UP * 1.5)
        w_uv_rect = Rectangle(height=2.5, width=1.5, color=GREEN, fill_color=GREEN, fill_opacity=0.2, stroke_opacity=0.4)
        w_uv_label = MarkupText("W<sub>UV</sub>", font_size=32, color=GREEN).move_to(w_uv_rect)
        w_uv_group = VGroup(w_uv_rect, w_uv_label).shift(LEFT * 1 + DOWN * 1.5)
        # 3. Setup Reconstructed Heads
        # The result of the up-projection: multiple heads for Keys and Values
        k_heads = VGroup()
        for _ in range(3):
            k_heads.add(Rectangle(height=0.5, width=2.0, color=BLUE, fill_color=BLUE, fill_opacity=0.7))
        k_heads.arrange(DOWN, buff=0.2).next_to(w_uk_group, RIGHT, buff=1.5)
        k_heads_label = MarkupText("Reconstructed\nKeys", font_size=20, color=BLUE).next_to(k_heads, UP, buff=0.1)
        k_heads_group = VGroup(k_heads, k_heads_label)
        v_heads = VGroup()
        for _ in range(3):
            v_heads.add(Rectangle(height=0.5, width=2.0, color=GREEN, fill_color=GREEN, fill_opacity=0.7))
        v_heads.arrange(DOWN, buff=0.2).next_to(w_uv_group, RIGHT, buff=1.5)
        v_heads_label = MarkupText("Reconstructed\nValues", font_size=20, color=GREEN).next_to(v_heads, UP, buff=0.1)
        v_heads_group = VGroup(v_heads, v_heads_label)
        # 4. Equation Overlay
        eq_text = MarkupText("k<sub>C</sub> = W<sub>UK</sub> * c<sub>KV</sub>", font_size=42, color=WHITE)
        eq_bg = BackgroundRectangle(eq_text, color=BLACK, fill_opacity=0.8, buff=0.2)
        equation_group = VGroup(eq_bg, eq_text).to_edge(UP, buff=0.5)
        # --- Animation Sequence ---
        # Start with c_KV present
        self.play(FadeIn(c_kv_group), run_time=1.0)
        # "To retrieve the information, we theoretically need to up-project the content."
        # Ghost matrices appear
        self.play(
            FadeIn(w_uk_group, shift=RIGHT),
            FadeIn(w_uv_group, shift=RIGHT),
            run_time=2.0
        )
        # "The compressed vector must interact with the Up-Projection matrices..."
        # Create copies of c_KV that move into the matrices
        c_kv_copy_k = c_kv_group.copy()
        c_kv_copy_v = c_kv_group.copy()
        self.play(
            c_kv_copy_k.animate.move_to(w_uk_group.get_center()).scale(0.8).set_opacity(0.5),
            c_kv_copy_v.animate.move_to(w_uv_group.get_center()).scale(0.8).set_opacity(0.5),
            run_time=2.0
        )
        # "...to reconstruct the full attention heads."
        # Expand from the matrices out to the heads
        # Create lines to visualize the projection
        line_k = Line(w_uk_group.get_right(), k_heads.get_left(), color=BLUE)
        line_v = Line(w_uv_group.get_right(), v_heads.get_left(), color=GREEN)
        self.play(
            Create(line_k),
            Create(line_v),
            ReplacementTransform(c_kv_copy_k, k_heads),
            ReplacementTransform(c_kv_copy_v, v_heads),
            Write(k_heads_label),
            Write(v_heads_label),
            run_time=3.0
        )
        # Show the equation governing this interaction
        self.play(
            FadeIn(equation_group, shift=DOWN),
            run_time=2.0
        )
        # Hold and Pulse to emphasize the relationship
        self.play(
            Indicate(w_uk_group, color=BLUE),
            Indicate(c_kv_group, color=YELLOW),
            run_time=2.62
        )
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 12.62
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
