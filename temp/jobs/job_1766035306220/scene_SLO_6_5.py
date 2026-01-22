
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
        # Scene 6: Optimization: Absorbed Matrix Multiplications (W_UQ and W_UK) - Part 5
        # 1. Setup Objects
        # Title
        title = Text("Optimization: Absorbed Matrix Multiplication", font_size=36, color=YELLOW)
        title.to_edge(UP)
        # Define Matrix Helpers
        def create_matrix_visual(color, label_str, height=2.5, width=1.5):
            rect = Rectangle(height=height, width=width, color=color, fill_opacity=0.2, fill_color=color)
            grid = VGroup()
            # Horizontal lines
            for i in range(1, 5):
                line = Line(start=rect.get_corner(UL) + DOWN * i * height / 5, 
                            end=rect.get_corner(UR) + DOWN * i * height / 5, 
                            color=color, stroke_opacity=0.5)
                grid.add(line)
            # Vertical lines
            for i in range(1, 3):
                line = Line(start=rect.get_corner(UL) + RIGHT * i * width / 3, 
                            end=rect.get_corner(DL) + RIGHT * i * width / 3, 
                            color=color, stroke_opacity=0.5)
                grid.add(line)
            label = Text(label_str, font_size=24, color=WHITE).move_to(rect.get_center())
            return VGroup(rect, grid, label)
        # Create W_UQ (Query Up-Projection)
        w_uq = create_matrix_visual(BLUE, "W_UQ")
        w_uq.shift(LEFT * 3)
        # Create W_UK (Key Up-Projection)
        w_uk = create_matrix_visual(GREEN, "W_UK")
        w_uk.shift(RIGHT * 3)
        # Ghosted Vectors (representing the halted expansion)
        ghost_vectors = VGroup()
        for i in range(5):
            arrow = Arrow(start=DOWN*2, end=UP*0.5, color=GREY, stroke_opacity=0.3)
            arrow.shift(LEFT * 2 + RIGHT * i)
            ghost_vectors.add(arrow)
        # Equation Parts
        eq_label_uq = Text("W_UQ", font_size=32, color=BLUE)
        eq_transp = Text("ᵀ", font_size=32, color=WHITE)
        eq_mult = Text("×", font_size=32, color=WHITE)
        eq_label_uk = Text("W_UK", font_size=32, color=GREEN)
        equation_group = VGroup(eq_label_uq, eq_transp, eq_mult, eq_label_uk)
        equation_group.arrange(RIGHT, buff=0.1)
        equation_group.to_edge(DOWN, buff=1.5)
        # Combined Matrix (The result)
        w_combined = create_matrix_visual(TEAL, "W_combined", height=2.5, width=2.5)
        w_combined.move_to(ORIGIN)
        # Final Equation Term
        eq_final = Text("W_absorbed", font_size=32, color=TEAL)
        eq_final.move_to(equation_group.get_center())
        # 2. Animations
        # Initial State
        self.play(Write(title), run_time=1)
        self.play(
            FadeIn(w_uq, shift=RIGHT),
            FadeIn(w_uk, shift=LEFT),
            FadeIn(ghost_vectors),
            run_time=1.5
        )
        # "But DeepSeek-V3 applies a crucial optimization..."
        # Halt expansion: Fade out ghost vectors
        self.play(
            FadeOut(ghost_vectors, scale=0.9),
            run_time=1.5
        )
        self.wait(0.5)
        # "Instead of expanding the vectors first, we merge..."
        # Show the equation forming below
        self.play(
            Write(equation_group),
            run_time=2
        )
        # "The matrix W-UQ and W-UK are multiplied together..."
        # Slide matrices toward each other
        self.play(
            w_uq.animate.move_to(LEFT * 0.8),
            w_uk.animate.move_to(RIGHT * 0.8),
            run_time=3
        )
        # "...before they ever touch the data."
        # Flash and Merge
        flash_rect = Square(side_length=3, color=YELLOW, stroke_width=0).set_opacity(0.5)
        flash_rect.move_to(ORIGIN)
        self.play(
            FadeIn(flash_rect, run_time=0.2),
            ReplacementTransform(VGroup(w_uq, w_uk), w_combined),
            ReplacementTransform(equation_group, eq_final),
            run_time=1.0
        )
        self.play(
            FadeOut(flash_rect, scale=1.5),
            run_time=0.5
        )
        # Emphasize result
        self.play(
            w_combined.animate.scale(1.1).set_color(YELLOW),
            eq_final.animate.scale(1.1).set_color(YELLOW),
            run_time=1.5
        )
        self.play(
            w_combined.animate.scale(1/1.1).set_color(TEAL),
            eq_final.animate.scale(1/1.1).set_color(TEAL),
            run_time=1.0
        )
        # Hold for narration to finish
        self.wait(4)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 18.092
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
