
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
        # Scene 1: Visualizing the Shift from Bulky KV Caches to Low-Rank Joint Compression (c_KV) - Part 4
        # Duration: ~12.764 seconds
        # 1. SETUP OBJECTS
        # -----------------------------
        # --- Left Side: Bulky Standard Cache ---
        # Represents the large memory footprint of standard KV caches
        # Using large Red rectangles to symbolize "Bulky" data
        bulky_k_rect = Rectangle(height=3.5, width=1.2, color=RED_E, fill_color=RED, fill_opacity=0.6)
        bulky_v_rect = Rectangle(height=3.5, width=1.2, color=RED_E, fill_color=RED, fill_opacity=0.6)
        bulky_cache_group = VGroup(bulky_k_rect, bulky_v_rect).arrange(RIGHT, buff=0.2)
        bulky_label_k = Text("Key Matrix", font_size=20, color=WHITE).move_to(bulky_k_rect)
        bulky_label_v = Text("Value Matrix", font_size=20, color=WHITE).move_to(bulky_v_rect)
        bulky_title = Text("Standard Cache", font_size=28, color=RED_A).next_to(bulky_cache_group, UP, buff=0.5)
        # Grouping the left side elements
        left_side_group = VGroup(bulky_cache_group, bulky_label_k, bulky_label_v, bulky_title)
        left_side_group.move_to(LEFT * 3.5)
        # --- Right Side: Efficient MLA Cache ---
        # Represents the compressed latent vector and positional embedding
        # Purple for c_KV (compressed), Yellow for k_R (RoPE)
        mla_c_kv_rect = Rectangle(height=1.5, width=0.6, color=PURPLE_E, fill_color=PURPLE, fill_opacity=0.8)
        mla_kr_rect = Rectangle(height=1.5, width=0.6, color=YELLOW_E, fill_color=YELLOW, fill_opacity=0.8)
        mla_cache_group = VGroup(mla_c_kv_rect, mla_kr_rect).arrange(RIGHT, buff=0.4)
        # Labels for the MLA components using unicode text
        mla_label_c = Text("c_KV", font_size=20, color=PURPLE_A).next_to(mla_c_kv_rect, DOWN, buff=0.2)
        mla_label_k = Text("k_R", font_size=20, color=YELLOW_A).next_to(mla_kr_rect, DOWN, buff=0.2)
        mla_title = Text("MLA Cache", font_size=28, color=GREEN).next_to(mla_cache_group, UP, buff=1.5) # Higher to match left title level
        # Aligning right title vertically with left title
        mla_title.align_to(bulky_title, UP)
        # Grouping the right side elements
        right_side_group = VGroup(mla_cache_group, mla_label_c, mla_label_k, mla_title)
        right_side_group.move_to(RIGHT * 3.5)
        # --- Separator & Overlay ---
        separator = Line(UP * 3.5, DOWN * 3.5, color=GREY)
        reduction_text = Text("Significant Memory Reduction", font_size=36, color=GREEN_B)
        reduction_text.to_edge(UP, buff=1.0)
        # 2. ANIMATION SEQUENCE
        # -----------------------------
        # Intro: Show the split screen comparison
        # Narration: "This architecture dramatically shrinks the memory footprint."
        self.play(
            FadeIn(left_side_group, shift=RIGHT),
            FadeIn(right_side_group, shift=LEFT),
            Create(separator),
            run_time=1.5
        )
        self.wait(1.0)
        # Highlight: Show the size difference visually
        # Narration: "During inference, the system discards the bulky intermediate projections..."
        # We emphasize the text overlay
        self.play(
            Write(reduction_text),
            run_time=1.5
        )
        # Transformation: Fade out the bulky cache to show it being "discarded"
        self.play(
            FadeOut(left_side_group, shift=LEFT),
            FadeOut(separator),
            # Dim the reduction text slightly or move it away, but let's just fade it out to clean up
            FadeOut(reduction_text),
            run_time=2.0
        )
        # Focus: Center the MLA cache to show what remains
        # Narration: "...and caches only the tiny compressed vector and the positional embedding."
        self.play(
            right_side_group.animate.scale(1.5).move_to(ORIGIN),
            run_time=2.0
        )
        # Emphasize the specific components remaining
        self.play(
            Indicate(mla_c_kv_rect, color=PURPLE_A, scale_factor=1.2),
            Indicate(mla_kr_rect, color=YELLOW_A, scale_factor=1.2),
            run_time=1.5
        )
        # Final hold to fill the time buffer
        self.wait(3.264)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 12.764
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
