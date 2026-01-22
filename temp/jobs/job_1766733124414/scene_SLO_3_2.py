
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
                # Scene 3: Efficient Memory Management: Multi-Head Latent Attention (MLA) for Faster Inference - Part 2
        # 1. Setup Title
        title = MathTex(r"\text{Standard Multi-Head Attention (MHA)}").scale(0.9).to_edge(UP)
        subtitle = MathTex(r"\text{Keys (K) \& Values (V) Cache}").scale(0.7).next_to(title, DOWN)
        self.play(Write(title), FadeIn(subtitle), run_time=1.5)
        # 2. Setup GPU VRAM Container (The "Bucket")
        # Placed on the right side
        vram_height = 5.0
        vram_width = 3.0
        vram_box = Rectangle(height=vram_height, width=vram_width, color=WHITE, stroke_width=4)
        vram_box.to_edge(RIGHT, buff=1.5)
        # Add label and "capacity" lines
        vram_label = MathTex(r"\text{GPU VRAM}").next_to(vram_box, DOWN)
        capacity_lines = VGroup(*[
            Line(vram_box.get_left(), vram_box.get_right(), stroke_opacity=0.3)
            for _ in range(4)
        ]).arrange(DOWN, buff=0.8).move_to(vram_box)
        self.play(
            Create(vram_box), 
            Write(vram_label),
            Create(capacity_lines),
            run_time=2.0
        )
        # 3. Define the Heavy Matrices (The "Full Resolution Photos")
        def create_kv_pair(index):
            # Create a dense grid representation for K and V to show "heaviness"
            # Key Matrix
            k_rect = Rectangle(height=0.8, width=1.2, color=TEAL, fill_opacity=0.6)
            k_label = MathTex(r"K_{" + str(index) + r"}", color=WHITE).scale(0.7)
            # Add grid lines to imply high resolution/density
            k_grid = VGroup()
            for i in range(1, 4):
                k_grid.add(Line(k_rect.get_left() + RIGHT*i*0.3, k_rect.get_right() - RIGHT*(1.2-i*0.3), stroke_width=1, stroke_opacity=0.5))
            k_group = VGroup(k_rect, k_grid, k_label)
            # Value Matrix
            v_rect = Rectangle(height=0.8, width=1.2, color=BLUE, fill_opacity=0.6)
            v_label = MathTex(r"V_{" + str(index) + r"}", color=WHITE).scale(0.7)
            # Add grid lines
            v_grid = VGroup()
            for i in range(1, 4):
                v_grid.add(Line(v_rect.get_left() + RIGHT*i*0.3, v_rect.get_right() - RIGHT*(1.2-i*0.3), stroke_width=1, stroke_opacity=0.5))
            v_group = VGroup(v_rect, v_grid, v_label)
            # Combine them side by side
            pair = VGroup(k_group, v_group).arrange(RIGHT, buff=0.1)
            return pair
        # 4. Animation Loop: Filling the Memory
        # We will spawn 4 batches to fill the container
        # Total time for this section: ~14 seconds
        # Positions inside the VRAM (stacking from bottom up)
        stack_positions = [
            vram_box.get_bottom() + UP * (0.7 + i * 1.2) for i in range(4)
        ]
        # Text to explain the analogy
        analogy_text = MathTex(r"\text{Storing full-resolution states...}").scale(0.7).to_edge(LEFT).shift(UP*1)
        self.play(Write(analogy_text), run_time=1.0)
        kv_objects = []
        for i in range(4):
            # 1. Create the pair on the left
            kv_pair = create_kv_pair(i+1)
            kv_pair.move_to(LEFT * 4) # Start position
            # 2. Animate appearance
            self.play(FadeIn(kv_pair), run_time=0.5)
            # 3. Move into VRAM
            # Use a path arc to make it look like it's being "loaded" in
            target_pos = stack_positions[i]
            self.play(
                kv_pair.animate.move_to(target_pos),
                rate_func=linear,
                run_time=2.5 
            )
            kv_objects.append(kv_pair)
            # Visual cue that memory is getting used (box border changes slightly)
            if i == 2:
                self.play(vram_box.animate.set_color(YELLOW), run_time=0.5)
        # 5. The "Memory Full" Event
        # Change box to RED
        self.play(
            vram_box.animate.set_color(RED),
            vram_box.animate.set_stroke(width=8),
            run_time=1.0
        )
        # 6. Warning Sign
        warning_box = Rectangle(color=RED, fill_color=BLACK, fill_opacity=0.9, height=1.5, width=4)
        warning_text = MathTex(r"\textbf{WARNING: OUT OF MEMORY}", color=RED)
        warning_group = VGroup(warning_box, warning_text).move_to(ORIGIN)
        # Flash the warning
        self.play(FadeIn(warning_group), run_time=0.5)
        self.play(
            warning_group.animate.scale(1.1),
            rate_func=linear,
            run_time=0.5
        )
        self.play(
            warning_group.animate.scale(1/1.1),
            rate_func=linear,
            run_time=0.5
        )
        # Final hold
        self.wait(1.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 22.652
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
