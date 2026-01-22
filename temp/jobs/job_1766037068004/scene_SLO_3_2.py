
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
        # Scene 3: Attention Calculation and Up-Projections (W_UQ, W_UK) within the MLA Mechanism - Part 2
        # Narration: "DeepSeek-V3 solves this with Multi-head Latent Attention, or MLA. Instead of caching raw Keys and Values, we perform Low-Rank Joint Compression, squeezing them into a single, compact latent vector, denoted as C-KV."
        # VISUAL PLAN:
        # 1. Old "Bulky KV" blocks appear and then vanish (representing the problem being solved).
        # 2. A funnel shape (Trapezoid) draws in the center (The Down-Projection).
        # 3. An "Input Stream" (represented by a large rectangle or grid) moves into the wide end.
        # 4. As it passes through, the funnel glows (W_DKV).
        # 5. The output emerges as a small, glowing yellow sphere (c_KV).
        kv_cache_group = VGroup()
        # 1. Create the "Bulky KV Blocks" (The old way)
        # Create a grid of squares to represent heavy data
        for x in range(3):
            for y in range(4):
                rect = Square(side_length=0.4)
                rect.set_fill(BLUE_E, opacity=0.8)
                rect.set_stroke(BLUE_A, width=1)
                rect.move_to(np.array([x * 0.5 - 4, y * 0.5 - 1, 0])) # Positioned LEFT
                kv_cache_group.add(rect)
        kv_label = Text("Raw KV Cache", font_size=20, color=BLUE_A)
        kv_label.next_to(kv_cache_group, UP)
        full_kv_obj = VGroup(kv_cache_group, kv_label)
        # 2. Define the Funnel (W_DKV / Down-Projection)
        # A trapezoid pointing right
        funnel_body = Polygon(
            [-1.5, 1.5, 0],  # Top Left
            [-1.5, -1.5, 0], # Bottom Left
            [1.5, -0.4, 0],  # Bottom Right (Narrow)
            [1.5, 0.4, 0]    # Top Right (Narrow)
        )
        funnel_body.set_stroke(TEAL, width=3)
        funnel_body.set_fill(TEAL, opacity=0.1)
        # Labels for the funnel
        w_dkv_label = Text("W_DKV", font_size=28, color=TEAL)
        w_dkv_label.move_to(funnel_body.get_center())
        compression_label = Text("Low-Rank Joint Compression", font_size=20, color=GREY)
        compression_label.next_to(funnel_body, DOWN, buff=0.5)
        funnel_group = VGroup(funnel_body, w_dkv_label, compression_label)
        # 3. Define the Input Stream (The data to be compressed)
        input_data = Rectangle(height=2.5, width=0.8)
        input_data.set_fill(BLUE, opacity=0.6)
        input_data.set_stroke(WHITE, width=1)
        input_data.move_to(np.array([-4, 0, 0])) # Start at far left
        input_label = Text("Input", font_size=18, color=WHITE)
        input_label.move_to(input_data.get_center())
        input_group = VGroup(input_data, input_label)
        # 4. Define the Output (The Latent Vector c_KV)
        # Using a Circle to represent a "sphere/atom" in 2D
        latent_sphere = Circle(radius=0.25)
        latent_sphere.set_fill(YELLOW, opacity=1)
        latent_sphere.set_stroke(ORANGE, width=2)
        latent_sphere.set_shadow(1.5) # Glow effect
        latent_sphere.move_to(np.array([1.5, 0, 0])) # Start at funnel exit
        ckv_label = Text("c_KV", font_size=24, color=YELLOW)
        ckv_label.next_to(latent_sphere, UP, buff=0.2)
        latent_group = VGroup(latent_sphere, ckv_label)
        # --- ANIMATION SEQUENCE (Total ~16s) ---
        # [0s-2s] Show the problem (Bulky Cache)
        self.play(FadeIn(full_kv_obj, shift=UP), run_time=1.5)
        self.wait(0.5)
        # [2s-4s] Vanish the problem (Context: "Instead of caching raw Keys and Values...")
        self.play(
            FadeOut(full_kv_obj, scale=0.8),
            run_time=1.5
        )
        # [4s-7s] Introduce the Solution (MLA Funnel)
        # Narration: "...we perform Low-Rank Joint Compression..."
        self.play(
            Create(funnel_body),
            Write(w_dkv_label),
            run_time=2.0
        )
        self.play(FadeIn(compression_label, shift=UP), run_time=1.0)
        # [7s-12s] The Compression Process
        # Move input into funnel, transform into sphere at the neck
        self.play(
            FadeIn(input_group, shift=RIGHT),
            run_time=1.0
        )
        # Animate input moving to center and shrinking/transforming into the sphere
        # We use a dummy target for the input to shrink into inside the funnel
        shrink_target = Rectangle(height=0.1, width=0.1).move_to(np.array([0, 0, 0])).set_opacity(0)
        self.play(
            input_group.animate.move_to(funnel_body.get_center()).scale(0.1).set_opacity(0),
            # Simultaneously, the funnel glows to show activity
            Indicate(w_dkv_label, color=YELLOW, scale_factor=1.2),
            Flash(funnel_body.get_center(), color=TEAL, line_length=0.5, num_lines=8),
            run_time=3.0
        )
        # [12s-16s] The Result emerges
        # Narration: "...squeezing them into a single, compact latent vector, denoted as C-KV."
        self.play(
            FadeIn(latent_sphere, scale=0.1),
            run_time=0.5
        )
        self.play(
            latent_sphere.animate.move_to(np.array([4, 0, 0])), # Move out to right
            run_time=2.0
        )
        self.play(
            Write(ckv_label),
            latent_sphere.animate.scale(1.2).set_color(YELLOW_A), # Pulse effect
            run_time=1.0
        )
        self.play(
            latent_sphere.animate.scale(1/1.2).set_color(YELLOW), # Return to normal
            run_time=0.5
        )
        self.wait(1.0) # Final pause to fill time
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 15.884
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
