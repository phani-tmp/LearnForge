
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
        # Scene 2: DeepSeek-V3 MLA: Low-Rank Joint Compression (c_KV) Mechanism - Part 5
        # Duration: ~20 seconds
        # 1. SETUP & TITLE
        title = Text("Inference Optimization: KV Cache", font_size=36, color=WHITE)
        title.to_edge(UP)
        self.play(Write(title), run_time=1.5)
        # 2. VISUALIZING THE MLA CACHE (LEFT SIDE)
        # Create a container representing the memory slot for one token
        cache_container = Rectangle(height=5, width=3, color=GREY, stroke_width=2)
        cache_container.to_edge(LEFT, buff=1.5).shift(DOWN * 0.5)
        container_label = Text("KV Cache Slot", font_size=24, color=GREY_B).next_to(cache_container, UP)
        self.play(
            Create(cache_container),
            FadeIn(container_label),
            run_time=1.5
        )
        # Create the compressed latent vector c_KV (Blue)
        c_kv_box = Rectangle(height=0.8, width=2.6, color=BLUE, fill_opacity=0.8)
        c_kv_label = Text("c_KV", font_size=24, color=WHITE).move_to(c_kv_box)
        c_kv_group = VGroup(c_kv_box, c_kv_label)
        # Start position outside
        c_kv_group.next_to(cache_container, RIGHT, buff=2)
        # Create the RoPE positional vector k^R (Yellow)
        kr_box = Rectangle(height=0.8, width=2.6, color=YELLOW, fill_opacity=0.8)
        kr_label = Text("k_R (Pos)", font_size=24, color=BLACK).move_to(kr_box)
        kr_group = VGroup(kr_box, kr_label)
        # Start position outside, below c_kv
        kr_group.next_to(c_kv_group, DOWN, buff=0.5)
        # Animate them moving into the cache slot
        self.play(
            c_kv_group.animate.move_to(cache_container.get_center() + UP * 0.5),
            kr_group.animate.move_to(cache_container.get_center() + DOWN * 0.5),
            run_time=2.0
        )
        # Text explanation for the vectors
        desc_text = Text("Storing only Compressed Latent + Position", font_size=20, color=WHITE)
        desc_text.next_to(cache_container, DOWN, buff=0.5)
        self.play(FadeIn(desc_text), run_time=1.0)
        self.wait(1)
        # 3. COMPARISON BAR CHART (RIGHT SIDE)
        # Define axes
        axes_origin = RIGHT * 1 + DOWN * 2
        y_axis = Line(start=axes_origin, end=axes_origin + UP * 4, color=WHITE)
        x_axis = Line(start=axes_origin, end=axes_origin + RIGHT * 5, color=WHITE)
        axes_label = Text("Memory Usage", font_size=24).next_to(y_axis, UP)
        self.play(
            Create(y_axis),
            Create(x_axis),
            Write(axes_label),
            run_time=1.5
        )
        # Standard Cache Bar (Red, Tall)
        bar_std_height = 3.5
        bar_std = Rectangle(height=0.1, width=1.5, color=RED, fill_opacity=0.8) # Start flat
        bar_std.move_to(axes_origin + RIGHT * 1.25 + UP * 0.05, aligned_edge=DOWN) # Anchor bottom
        label_std = Text("Standard", font_size=20, color=RED_A).next_to(bar_std, DOWN)
        # MLA Cache Bar (Green, Short)
        bar_mla_height = 0.5 # significantly smaller
        bar_mla = Rectangle(height=0.1, width=1.5, color=GREEN, fill_opacity=0.8) # Start flat
        bar_mla.move_to(axes_origin + RIGHT * 3.5 + UP * 0.05, aligned_edge=DOWN) # Anchor bottom
        label_mla = Text("MLA", font_size=20, color=GREEN_A).next_to(bar_mla, DOWN)
        self.play(
            FadeIn(label_std),
            FadeIn(label_mla),
            run_time=0.5
        )
        # Grow the bars
        self.play(
            bar_std.animate.stretch_to_fit_height(bar_std_height, about_edge=DOWN),
            bar_mla.animate.stretch_to_fit_height(bar_mla_height, about_edge=DOWN),
            run_time=2.5
        )
        # 4. HIGHLIGHTING EFFICIENCY
        # Add a reduction arrow/text
        reduction_arrow = Arrow(
            start=bar_std.get_top() + RIGHT * 0.2,
            end=bar_mla.get_top() + LEFT * 0.2,
            color=WHITE,
            buff=0.1
        )
        reduction_text = Text("Drastic Reduction", font_size=24, color=YELLOW)
        reduction_text.next_to(reduction_arrow, UP)
        self.play(
            GrowArrow(reduction_arrow),
            Write(reduction_text),
            run_time=1.5
        )
        # Highlight the MLA bar with a glow/box
        highlight_box = SurroundingRectangle(bar_mla, color=YELLOW, buff=0.1)
        self.play(Create(highlight_box), run_time=1.0)
        # Final pause to fill time
        self.wait(5.0)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 19.988
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
