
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
        # Scene 7: Final Attention Score Calculation and Output Projection (W_O) - Part 7
        # 1. Setup Objects
        # Query Vector (Left)
        query_box = VGroup(*[Rectangle(height=0.5, width=0.5, fill_opacity=0.8, color=BLUE) for _ in range(4)])
        query_box.arrange(DOWN, buff=0.1)
        query_box.move_to(LEFT * 5)
        query_label = Text("Query", font_size=20, color=BLUE).next_to(query_box, UP)
        # Compressed KV Representation (Middle-Left) - glowing nodes
        kv_nodes = VGroup(*[Circle(radius=0.15, fill_opacity=1, color=TEAL) for _ in range(4)])
        kv_nodes.arrange(DOWN, buff=0.4)
        kv_nodes.move_to(LEFT * 2)
        kv_label = Text("Compressed KV", font_size=20, color=TEAL).next_to(kv_nodes, UP)
        # Interaction Lines (Beams)
        beams = VGroup()
        for q_part in query_box:
            for k_part in kv_nodes:
                line = Line(q_part.get_right(), k_part.get_left(), stroke_width=1, color=YELLOW)
                beams.add(line)
        # Intermediate Vector u_t (Center)
        u_t_vec = VGroup(*[Rectangle(height=0.5, width=0.5, fill_opacity=0.8, color=GREEN) for _ in range(4)])
        u_t_vec.arrange(DOWN, buff=0.1)
        u_t_vec.move_to(RIGHT * 1)
        u_t_label = Text("u_t", font_size=24, color=GREEN).next_to(u_t_vec, UP)
        # Output Projection Matrix W_O (Right)
        matrix_grid = VGroup()
        for i in range(4):
            row = VGroup(*[Square(side_length=0.5, stroke_color=GREY, stroke_width=2) for _ in range(4)])
            row.arrange(RIGHT, buff=0)
            matrix_grid.add(row)
        matrix_grid.arrange(DOWN, buff=0)
        matrix_grid.move_to(RIGHT * 4)
        wo_label = Text("W_O", font_size=24, color=WHITE).next_to(matrix_grid, UP)
        # Final Output Vector (Far Right)
        final_out = VGroup(*[Rectangle(height=0.5, width=0.5, fill_opacity=1, color=YELLOW) for _ in range(4)])
        final_out.arrange(DOWN, buff=0.1)
        final_out.next_to(matrix_grid, RIGHT, buff=0.5)
        # Logo for Outro
        logo_hex = RegularPolygon(n=6, color=BLUE_E, fill_opacity=1).scale(1.5)
        logo_text = Text("DeepSeek-V3", font_size=48, weight="BOLD", color=WHITE)
        logo_sub = Text("Efficient Inference", font_size=32, color=YELLOW).next_to(logo_text, DOWN)
        logo_group = VGroup(logo_hex, logo_text, logo_sub).center()
        logo_text.move_to(logo_hex.get_center()) # Center text on shape
        logo_sub.next_to(logo_hex, DOWN)
        # 2. Animation Sequence
        # Step 1: Introduce Query and Compressed KV
        self.play(
            FadeIn(query_box, shift=RIGHT),
            FadeIn(query_label),
            FadeIn(kv_nodes, shift=LEFT),
            FadeIn(kv_label),
            run_time=1.5
        )
        # Step 2: Attention Interaction (Beams)
        self.play(Create(beams), run_time=1.5)
        self.play(beams.animate.set_color(YELLOW).set_stroke(width=2, opacity=0.5), run_time=0.5)
        # Step 3: Convergence to u_t
        # Animate beams and kv nodes merging into u_t
        self.play(
            FadeOut(query_box),
            FadeOut(query_label),
            Transform(beams, u_t_vec),
            Transform(kv_nodes, u_t_vec),
            FadeIn(u_t_label, shift=UP),
            FadeOut(kv_label),
            run_time=2.0
        )
        # Note: beams and kv_nodes transform into u_t_vec. 
        # We remove the original u_t_vec fadein to avoid duplication, the transform handles it.
        # We need to ensure the target u_t_vec is visible.
        self.add(u_t_vec) 
        # Step 4: Show Output Projection Matrix
        self.play(
            FadeIn(matrix_grid),
            Write(wo_label),
            run_time=1.5
        )
        # Step 5: Projection Animation
        # Move u_t through the matrix
        temp_vec = u_t_vec.copy()
        self.play(
            temp_vec.animate.move_to(matrix_grid.get_center()).set_opacity(0.5),
            run_time=1.0
        )
        # Flash the matrix to symbolize computation
        self.play(
            matrix_grid.animate.set_color(YELLOW),
            run_time=0.5
        )
        self.play(
            matrix_grid.animate.set_color(GREY),
            ReplacementTransform(temp_vec, final_out),
            run_time=1.0
        )
        # Step 6: Final Result Highlight
        self.play(
            final_out.animate.scale(1.1).set_color(GOLD),
            run_time=0.5
        )
        self.play(final_out.animate.scale(1/1.1), run_time=0.5)
        # Step 7: Outro - Efficient Inference
        # Fade everything out
        all_on_screen = VGroup(
            beams, kv_nodes, u_t_vec, u_t_label, 
            matrix_grid, wo_label, final_out
        )
        self.play(
            FadeOut(all_on_screen),
            run_time=1.0
        )
        # Fade in Logo
        self.play(
            DrawBorderThenFill(logo_hex),
            Write(logo_text),
            run_time=1.5
        )
        self.play(FadeIn(logo_sub, shift=UP), run_time=1.0)
        self.wait(1)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 13.292
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
