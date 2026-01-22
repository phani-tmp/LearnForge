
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
        # 1. Setup - Define Styles
        # DeepSeek Colors
        c_kv_color = TEAL
        k_rope_color = GREEN
        # Standard Colors
        std_k_color = RED
        std_v_color = BLUE
        # 2. Create DeepSeek Cache Objects (The "Slim" Result)
        # c_KV is the compressed latent vector
        c_kv_rect = Rectangle(width=0.6, height=4.0, color=c_kv_color, fill_opacity=0.6)
        c_kv_label = Text("c_KV", font_size=24).next_to(c_kv_rect, UP, buff=0.1)
        c_kv_desc = Text("Compressed\nLatent", font_size=16, line_spacing=1).next_to(c_kv_rect, DOWN, buff=0.2)
        # k_R is the RoPE key (usually smaller/part of the head)
        k_rope_rect = Rectangle(width=0.3, height=2.0, color=k_rope_color, fill_opacity=0.6)
        k_rope_label = Text("k_R", font_size=24).next_to(k_rope_rect, UP, buff=0.1)
        k_rope_desc = Text("RoPE\nKey", font_size=16, line_spacing=1).next_to(k_rope_rect, DOWN, buff=0.2)
        # Grouping DeepSeek elements
        # Align bottoms for a "memory stack" look, or center. Center is cleaner for abstraction.
        ds_group = VGroup(c_kv_rect, k_rope_rect).arrange(RIGHT, buff=0.2, aligned_edge=DOWN)
        # Re-position labels after arrange
        c_kv_label.next_to(c_kv_rect, UP, buff=0.1)
        k_rope_label.next_to(k_rope_rect, UP, buff=0.1)
        c_kv_desc.next_to(c_kv_rect, DOWN, buff=0.2)
        k_rope_desc.next_to(k_rope_rect, DOWN, buff=0.2)
        ds_full_group = VGroup(ds_group, c_kv_label, k_rope_label, c_kv_desc, k_rope_desc)
        ds_title = Text("DeepSeek-V3 Cache", font_size=32, color=TEAL).next_to(ds_full_group, UP, buff=0.5)
        ds_full_group.add(ds_title)
        # 3. Create Standard KV Cache Objects (The "Bulky" Comparison)
        # Standard cache stores full Key and Value heads for every token
        std_k_rect = Rectangle(width=2.5, height=4.0, color=std_k_color, fill_opacity=0.3)
        std_v_rect = Rectangle(width=2.5, height=4.0, color=std_v_color, fill_opacity=0.3)
        std_group = VGroup(std_k_rect, std_v_rect).arrange(RIGHT, buff=0.1)
        std_k_label = Text("Standard Keys", font_size=24).move_to(std_k_rect.get_center())
        std_v_label = Text("Standard Values", font_size=24).move_to(std_v_rect.get_center())
        std_full_group = VGroup(std_group, std_k_label, std_v_label)
        std_title = Text("Standard KV Cache", font_size=32, color=GREY).next_to(std_full_group, UP, buff=0.5)
        std_full_group.add(std_title)
        # 4. Positioning for Side-by-Side
        ds_full_group.move_to(RIGHT * 3.5)
        std_full_group.move_to(LEFT * 3)
        # 5. Animation Sequence
        # Narration: "Crucially, only this compressed latent vector and the small RoPE key are cached."
        # Action: Reveal the DeepSeek Cache components clearly.
        self.play(
            Create(c_kv_rect),
            Write(c_kv_label),
            Write(c_kv_desc),
            run_time=2
        )
        self.play(
            Create(k_rope_rect),
            Write(k_rope_label),
            Write(k_rope_desc),
            Write(ds_title),
            run_time=2
        )
        # Narration: "This results in a KV Cache that is significantly smaller than standard models..."
        # Action: Fade in the massive Standard Cache on the left for contrast.
        self.play(
            FadeIn(std_full_group, shift=RIGHT),
            run_time=2
        )
        # Visual Comparison lines
        # Draw dashed lines to show height is similar (context length) but width (memory per token) is vastly different
        top_line = DashedLine(std_group.get_top(), ds_group.get_top(), color=GREY_B)
        bottom_line = DashedLine(std_group.get_bottom(), ds_group.get_bottom(), color=GREY_B)
        # Width comparison
        std_width_line = DoubleArrow(std_group.get_left(), std_group.get_right(), buff=0, color=RED).next_to(std_group, DOWN, buff=0.5)
        ds_width_line = DoubleArrow(ds_group.get_left(), ds_group.get_right(), buff=0, color=TEAL).align_to(std_width_line, UP)
        std_size_text = Text("Huge Memory Footprint", font_size=20, color=RED).next_to(std_width_line, DOWN)
        ds_size_text = Text("93% Smaller", font_size=20, color=TEAL).next_to(ds_width_line, DOWN)
        self.play(
            Create(std_width_line),
            Create(ds_width_line),
            Write(std_size_text),
            Write(ds_size_text),
            run_time=2.5
        )
        # Narration: "...enabling massive efficiency gains."
        # Action: Highlight the DeepSeek side, dim the Standard side.
        self.play(
            std_full_group.animate.set_opacity(0.2),
            std_width_line.animate.set_opacity(0.2),
            std_size_text.animate.set_opacity(0.2),
            Indicate(ds_full_group, color=TEAL),
            run_time=2.5
        )
        # Final Wait to fill time
        self.wait(2.196)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 13.196
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
