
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
        # --- Asset Setup ---
        # 1. The Compressed Vectors (Initially in center)
        # c_KV: The compressed latent vector (Yellow)
        c_kv_rect = Rectangle(width=0.8, height=4, color=YELLOW, fill_opacity=0.8)
        c_kv_label = Text("c_KV", font_size=24).next_to(c_kv_rect, UP, buff=0.1)
        c_kv_group = VGroup(c_kv_rect, c_kv_label)
        # k_R: The RoPE key (Blue)
        k_r_rect = Rectangle(width=0.8, height=4, color=BLUE, fill_opacity=0.8)
        k_r_label = Text("k_R", font_size=24).next_to(k_r_rect, UP, buff=0.1)
        k_r_group = VGroup(k_r_rect, k_r_label)
        # Combine into the items to be cached
        cached_items = VGroup(c_kv_group, k_r_group).arrange(RIGHT, buff=0.5).move_to(ORIGIN)
        # 2. The Storage Area (Target location)
        storage_box = Rectangle(width=4.5, height=6, color=WHITE, stroke_width=3)
        storage_text = Text("KV Cache Memory", font_size=24).next_to(storage_box, UP)
        storage_area = VGroup(storage_box, storage_text).shift(RIGHT * 3.5)
        # 3. The Standard KV Matrices (Ghosted comparison)
        # Much larger to show inefficiency of standard approach
        std_k = Rectangle(width=2.5, height=5, color=GREY, fill_opacity=0.2, stroke_color=GREY)
        std_v = Rectangle(width=2.5, height=5, color=GREY, fill_opacity=0.2, stroke_color=GREY)
        std_group = VGroup(std_k, std_v).arrange(RIGHT, buff=0.3).shift(LEFT * 3.5)
        std_label = Text("Standard Expanded KV", font_size=20, color=GREY).next_to(std_group, UP)
        std_full = VGroup(std_group, std_label)
        # Cross-out lines for the standard matrices
        cross_line_1 = Line(std_group.get_corner(UL), std_group.get_corner(DR), color=RED, stroke_width=4)
        cross_line_2 = Line(std_group.get_corner(UR), std_group.get_corner(DL), color=RED, stroke_width=4)
        cross_mark = VGroup(cross_line_1, cross_line_2)
        # Final Labels
        cached_info = Text("Cached Items: c_KV, k_R", font_size=22, color=YELLOW).next_to(storage_box, DOWN)
        reduction_label = Text("Massive Memory Reduction", font_size=32, color=GREEN).to_edge(UP)
        # --- Animation Sequence (Total ~16s) ---
        # Start with vectors visible (context from previous scene)
        self.add(cached_items)
        # 1. Zoom Out / Move to Storage (Narr: "Here lies the cache strategy.")
        # Simulate zooming out by shrinking vectors and introducing the storage box
        self.play(
            cached_items.animate.scale(0.7).move_to(storage_box.get_center()),
            FadeIn(storage_area),
            run_time=2.5
        )
        # 2. Show Standard Comparison (Narr: "During inference, we do not store...")
        # Fade in the bulky standard matrices on the left
        self.play(FadeIn(std_full), run_time=2.0)
        # Cross them out (Narr: "...expanded Keys and Values.")
        self.play(
            Create(cross_mark),
            std_full.animate.set_opacity(0.3),
            run_time=2.0
        )
        # 3. Emphasize Cache (Narr: "We only cache the compressed latent vector...")
        # Highlight the vectors inside the storage
        self.play(
            Indicate(c_kv_rect, color=YELLOW, scale_factor=1.1),
            Indicate(k_r_rect, color=BLUE, scale_factor=1.1),
            Write(cached_info),
            run_time=3.0
        )
        # 4. Highlight Reduction (Narr: "This results in a massive reduction...")
        # Show comparison lines indicating width/memory usage
        width_std = Line(std_group.get_left(), std_group.get_right(), color=RED).next_to(std_group, DOWN, buff=0.2)
        width_cache = Line(cached_items.get_left(), cached_items.get_right(), color=GREEN).next_to(cached_info, DOWN, buff=0.2)
        self.play(
            FadeIn(reduction_label),
            Create(width_std),
            Create(width_cache),
            run_time=2.0
        )
        # Final Wait to fill time and let viewer absorb
        self.wait(4.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 16.124000000000002
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
