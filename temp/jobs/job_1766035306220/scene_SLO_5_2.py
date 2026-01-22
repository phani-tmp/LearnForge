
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
        # 1. Setup Objects for the "Bulky Matrices" (Previous Scene Context)
        # Create a grid of squares to represent heavy memory usage
        matrix_rows = 6
        matrix_cols = 8
        bulky_matrices = VGroup()
        for i in range(matrix_rows):
            for j in range(matrix_cols):
                sq = Square(side_length=0.4)
                sq.set_fill(RED_E, opacity=0.8)
                sq.set_stroke(RED_A, width=1)
                sq.move_to(np.array([(j - matrix_cols/2)*0.45, (i - matrix_rows/2)*0.45, 0]))
                bulky_matrices.add(sq)
        bulky_matrices.move_to(ORIGIN)
        bulky_label = Text("Full KV Cache", font_size=36, color=RED).next_to(bulky_matrices, UP)
        # 2. Title Setup
        title = Text("Multi-head Latent Attention (MLA)", font_size=42, color=BLUE)
        title.to_edge(UP)
        # 3. Schematic Setup
        # Input State h_t
        input_h = VGroup()
        input_rect = Rectangle(height=3, width=0.8, color=BLUE, fill_opacity=0.5)
        input_label = Text("h_t", font_size=24).move_to(input_rect.get_center())
        input_desc = Text("Hidden State", font_size=20, color=BLUE_A).next_to(input_rect, DOWN)
        input_h.add(input_rect, input_label, input_desc)
        input_h.move_to(LEFT * 4)
        # The Split / Pathways
        # Pathway 1: Compression (The main focus)
        arrow_compress = Arrow(start=input_h.get_right(), end=RIGHT * 0.5, color=YELLOW)
        compressor_shape = Polygon(
            [-1, 1.5, 0], [1, 1.5, 0], [0.4, -1.5, 0], [-0.4, -1.5, 0],
            color=YELLOW, fill_opacity=0.2
        ).scale(0.6).move_to(ORIGIN)
        compressor_label = Text("Compression", font_size=18, color=YELLOW).next_to(compressor_shape, UP, buff=0.1)
        # The Latent Vector c_KV
        latent_vec = VGroup()
        latent_rect = Rectangle(height=1.2, width=0.8, color=GREEN, fill_opacity=0.8)
        latent_text = Text("c_KV", font_size=24).move_to(latent_rect.get_center())
        latent_desc = Text("Compressed Latent", font_size=20, color=GREEN_A).next_to(latent_rect, DOWN)
        latent_vec.add(latent_rect, latent_text, latent_desc)
        latent_vec.move_to(RIGHT * 4)
        # Connection from compressor to latent
        arrow_out = Arrow(start=compressor_shape.get_right(), end=latent_vec.get_left(), color=GREEN)
        # Pathway 2: RoPE (Side path, mentioned in prompt context "and RoPE Keys")
        # We visualize this as a smaller branch to show the "split"
        rope_path_start = input_h.get_right() + UP * 1.0
        rope_arrow = Arrow(start=rope_path_start, end=rope_path_start + RIGHT * 2 + UP * 0.5, color=GREY, buff=0)
        rope_label = Text("RoPE Keys", font_size=18, color=GREY).next_to(rope_arrow, UR, buff=0.1)
        # Core Innovation Text
        innovation_text = Text("Low-Rank Joint Compression", font_size=32, color=YELLOW)
        innovation_text.next_to(title, DOWN, buff=0.5)
        # Squeezing visualization elements
        big_tensor_rep = Rectangle(height=2.5, width=1.5, color=BLUE_E, fill_opacity=0.6).move_to(compressor_shape.get_center())
        small_tensor_rep = Rectangle(height=0.8, width=0.4, color=GREEN_E, fill_opacity=0.9).move_to(compressor_shape.get_center())
        # --- ANIMATION SEQUENCE ---
        # 1. Show Bulky Matrices (Context) - 0.5s
        self.add(bulky_matrices, bulky_label)
        self.wait(0.5)
        # 2. Shatter Effect - 2.0s
        # Create random vectors for each square to fly away
        shatter_anims = []
        for sq in bulky_matrices:
            rand_vec = np.array([random.uniform(-1, 1), random.uniform(-1, 1), 0])
            # Fly outward and fade
            shatter_anims.append(sq.animate.shift(rand_vec * 4).set_opacity(0).rotate(random.uniform(-3, 3)))
        self.play(
            AnimationGroup(*shatter_anims, run_time=1.5, lag_ratio=0.01),
            FadeOut(bulky_label, run_time=1.0)
        )
        # 3. Title and Input - 3.0s
        self.play(Write(title), run_time=1.5)
        self.play(FadeIn(input_h, shift=RIGHT), run_time=1.5)
        # 4. The Split and Compression Structure - 3.0s
        # Show the flow splitting
        self.play(
            Create(arrow_compress),
            Create(compressor_shape),
            Write(compressor_label),
            Create(rope_arrow),
            Write(rope_label),
            run_time=2.0
        )
        # 5. The "Squeezing" Animation - 4.0s
        # Show a large block entering the compressor and shrinking
        self.play(FadeIn(big_tensor_rep), run_time=0.5)
        self.play(
            Transform(big_tensor_rep, small_tensor_rep),
            run_time=1.5
        )
        # Move the small result to the output position and transform into the labeled vector
        self.play(
            ReplacementTransform(big_tensor_rep, latent_vec), # big_tensor_rep is now the small one
            Create(arrow_out),
            run_time=1.5
        )
        # 6. Core Innovation Label & Highlight - 4.0s
        self.play(Write(innovation_text), run_time=1.5)
        # Emphasize the size difference
        comparison_line = Line(input_rect.get_top(), input_rect.get_bottom(), color=BLUE)
        comparison_brace = Line(ORIGIN, UP*0.5).set_opacity(0) # Dummy for alignment if needed, but using simple scaling
        self.play(
            input_rect.animate.set_stroke(width=4),
            latent_rect.animate.set_stroke(width=4),
            Flash(latent_rect, color=GREEN, line_length=0.2),
            run_time=1.5
        )
        self.wait(2.248) # Pad to reach ~16.748s total
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 16.748
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
