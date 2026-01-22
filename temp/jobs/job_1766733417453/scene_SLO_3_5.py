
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
                # --- CONFIGURATION & ASSETS ---
        # Colors
        COLOR_LATENT = TEAL
        COLOR_EXPANDED = BLUE_E
        COLOR_QUERY = YELLOW
        COLOR_W_UP = GREEN
        COLOR_W_ABSORBED = GOLD
        # 1. VISUAL SETUP: Compressed Latent Vectors
        # Represented as a stack of small vertical bars (the "zipped" file)
        latent_vectors = VGroup(*[
            Rectangle(height=1.2, width=0.2, fill_opacity=0.8, color=COLOR_LATENT, stroke_width=1)
            for _ in range(8)
        ]).arrange(RIGHT, buff=0.15)
        latent_vectors.move_to(RIGHT * 3)
        # Label for Latents
        latent_label = MathTex(r"c_{lat}", color=COLOR_LATENT).next_to(latent_vectors, UP)
        # The Query "Beam" (Abstract representation of the model looking for info)
        query_beam = Arrow(start=LEFT*3, end=LEFT*1, color=COLOR_QUERY, buff=0)
        query_label = MathTex(r"q", color=COLOR_QUERY).next_to(query_beam, UP)
        query_group = VGroup(query_beam, query_label).move_to(LEFT * 4)
        # NARRATION: "The true magic of MLA happens during inference..."
        self.play(
            FadeIn(latent_vectors, shift=LEFT),
            Write(latent_label),
            FadeIn(query_group, shift=RIGHT),
            run_time=2
        )
        # 2. THE "UNZIP" METAPHOR (Negative Constraint)
        # Show phantom expansion to large vectors, then cancel it
        # Create ghost large vectors
        expanded_vectors = VGroup(*[
            Rectangle(height=3.0, width=0.2, fill_opacity=0.3, color=COLOR_EXPANDED, stroke_width=1)
            for _ in range(8)
        ]).arrange(RIGHT, buff=0.15).move_to(latent_vectors.get_center())
        # NARRATION: "...the model doesn't need to 'unzip' these files..."
        self.play(Transform(latent_vectors.copy(), expanded_vectors, replace_mobject_with_target_in_scene=True), run_time=1.5)
        # Cross out the expansion to show it doesn't happen
        cross = Cross(expanded_vectors, scale_factor=0.8, color=RED)
        self.play(Create(cross), run_time=0.5)
        self.wait(1)
        # Fade out the "Wrong" way
        self.play(
            FadeOut(expanded_vectors),
            FadeOut(cross),
            run_time=1
        )
        # 3. MATRIX ABSORPTION (The Core Math)
        # NARRATION: "...Through a process called Matrix Absorption..."
        # Define Matrices
        # W_UP: The Up-Projection matrix (normally expands latent c to hidden size)
        # Represented as a tall, thin rectangle (expands dimension)
        matrix_up = Rectangle(height=2.5, width=1.0, fill_color=COLOR_W_UP, fill_opacity=0.6, color=WHITE)
        label_up = MathTex(r"W_{UP}", color=WHITE, font_size=30).move_to(matrix_up.get_center())
        w_up_group = VGroup(matrix_up, label_up).move_to(ORIGIN)
        # Position W_UP between Query and Latents initially
        w_up_group.move_to(LEFT * 0.5)
        # The Equation
        # Initial: q^T * (W_UP * c)
        equation_initial = MathTex(
            r"Score =", r"q^T", r"\cdot", r"(", r"W_{UP}", r"\cdot", r"c_{lat}", r")"
        ).scale(0.8).to_edge(UP, buff=1)
        # Color the equation parts
        equation_initial[1].set_color(COLOR_QUERY)
        equation_initial[4].set_color(COLOR_W_UP)
        equation_initial[6].set_color(COLOR_LATENT)
        self.play(
            FadeIn(w_up_group, shift=DOWN),
            Write(equation_initial),
            run_time=2
        )
        # NARRATION: "...the model's 'Query' can interact directly..."
        # Animate the Associativity Property: Move brackets
        # Target: (q^T * W_UP) * c
        equation_final = MathTex(
            r"Score =", r"(", r"q^T", r"\cdot", r"W_{UP}", r")", r"\cdot", r"c_{lat}"
        ).scale(0.8).to_edge(UP, buff=1)
        equation_final[2].set_color(COLOR_QUERY)
        equation_final[4].set_color(COLOR_W_UP)
        equation_final[7].set_color(COLOR_LATENT)
        # Visual Matrix Merge
        # Move W_UP towards Query (Left)
        # Create a new "Absorbed" matrix representing (q W_UP)
        matrix_absorbed = Rectangle(height=1.0, width=1.5, fill_color=COLOR_W_ABSORBED, fill_opacity=0.8, color=WHITE)
        label_absorbed = MathTex(r"Q_{absorbed}", color=BLACK, font_size=24).move_to(matrix_absorbed.get_center())
        absorbed_group = VGroup(matrix_absorbed, label_absorbed).move_to(query_beam.get_end() + RIGHT*0.75)
        # Animation: Slide W_UP left and merge into Query beam logic
        self.play(
            ReplacementTransform(equation_initial, equation_final),
            w_up_group.animate.move_to(query_beam.get_end() + RIGHT*0.5).scale(0.5).set_opacity(0), # Shrink into query
            Transform(query_beam, absorbed_group), # Query transforms into the absorbed block
            FadeOut(query_label), # Label q is replaced by Absorbed label inside box
            run_time=3,
            rate_func=smooth
        )
        # 4. SCANNING & CONCLUSION
        # NARRATION: "It's like being able to read a zipped file..."
        # The new absorbed block scans the compressed vectors
        # It moves closer to the latents and "scans" them
        scan_path = Line(latent_vectors.get_left() + UP*0.5, latent_vectors.get_right() + UP*0.5)
        # Create a scanning beam/highlight
        scanner = Rectangle(height=1.4, width=0.3, color=COLOR_W_ABSORBED, stroke_width=0, fill_opacity=0.4)
        scanner.move_to(latent_vectors[0].get_center())
        # Text Overlay
        final_text = Tex(r"Matrix Absorption = \\ Zero Decompression Overhead", color=WHITE)
        final_text.next_to(equation_final, DOWN, buff=0.5)
        bg_rect = SurroundingRectangle(final_text, fill_color=BLACK, fill_opacity=0.8, buff=0.2)
        # Move the Absorbed Query Block to "read" the latents
        self.play(
            absorbed_group.animate.next_to(latent_vectors, LEFT, buff=0.2),
            FadeIn(scanner),
            run_time=1.5
        )
        self.play(
            scanner.animate.move_to(latent_vectors[-1].get_center()),
            FadeIn(bg_rect),
            Write(final_text),
            run_time=3,
            rate_func=linear
        )
        # Highlight the compressed nature one last time
        highlight_box = SurroundingRectangle(latent_vectors, color=TEAL, buff=0.1)
        self.play(Create(highlight_box), run_time=1)
        # Final hold
        self.wait(3)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 26.108
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
