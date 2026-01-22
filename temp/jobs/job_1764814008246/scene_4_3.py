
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
        # 1. SETUP OBJECTS
        # Define geometry for the vector cells
        cell_height = 0.6
        cell_width = 2.5
        cell_style = {
            "stroke_color": BLUE_A, 
            "stroke_width": 2, 
            "fill_color": BLUE_E, 
            "fill_opacity": 0.9
        }
        # Create the top section of the vector (Indices 0-3)
        top_cells = VGroup(*[Rectangle(height=cell_height, width=cell_width, **cell_style) for _ in range(4)])
        top_cells.arrange(DOWN, buff=0)
        # Create the bottom section of the vector (Indices 510-511)
        bottom_cells = VGroup(*[Rectangle(height=cell_height, width=cell_width, **cell_style) for _ in range(2)])
        bottom_cells.arrange(DOWN, buff=0)
        # Create ellipsis dots (initially invisible)
        dots = VGroup(*[Dot(color=WHITE, radius=0.08) for _ in range(3)])
        dots.arrange(DOWN, buff=0.2)
        # Group for the initial compact state (Top and Bottom attached)
        # This represents the vector before we emphasize its length
        vector_group = VGroup(top_cells, bottom_cells).arrange(DOWN, buff=0)
        vector_group.move_to(ORIGIN)
        # Define the Brace and Label
        brace_small = Brace(vector_group, RIGHT, buff=0.2)
        label_text = Text("d_model = 512", font_size=32, color=YELLOW)
        label_text.next_to(brace_small, RIGHT, buff=0.2)
        # 2. ANIMATION SEQUENCE (Total ~12s)
        # A. Zoom in on a single vector column (0s - 2s)
        # Simulate zooming in by Fading In with a scale effect
        self.play(
            FadeIn(vector_group, scale=0.5),
            run_time=2
        )
        # B. Bracket appears and Label (2s - 5s)
        # Narration: "This fixed dimension is denoted as d-model."
        self.play(
            GrowFromCenter(brace_small),
            Write(label_text),
            run_time=2
        )
        self.wait(1)
        # C. Extend Vector Downwards (5s - 8s)
        # Narration: "In the original paper's base model, every single token..."
        # Calculate target positions for expansion
        expansion_gap = 2.0
        # Determine the full height of the expanded vector for the new brace
        full_height = top_cells.height + expansion_gap + bottom_cells.height
        # Create a dummy line to define the size of the large brace
        dummy_line = Line(ORIGIN + UP * full_height / 2, ORIGIN + DOWN * full_height / 2)
        dummy_line.move_to(vector_group.get_center()) # Ensure it's centered
        brace_large = Brace(dummy_line, RIGHT, buff=0.2)
        # Position dots in the center (they will fade in)
        dots.move_to(vector_group.get_center())
        self.play(
            top_cells.animate.shift(UP * expansion_gap / 2),
            bottom_cells.animate.shift(DOWN * expansion_gap / 2),
            FadeIn(dots, shift=DOWN * 0.2),
            ReplacementTransform(brace_small, brace_large),
            label_text.animate.next_to(brace_large, RIGHT, buff=0.2),
            run_time=3
        )
        # D. Emphasize depth with indices and scanning (8s - 12s)
        # Narration: "...projected into a vector space with a size of exactly 512 dimensions."
        # Add indices to clarify the range
        idx_0 = Text("0", font_size=24, color=GREY_B).next_to(top_cells[0], LEFT, buff=0.2)
        idx_511 = Text("511", font_size=24, color=GREY_B).next_to(bottom_cells[-1], LEFT, buff=0.2)
        # Create a highlighter box
        scanner = Rectangle(width=cell_width, height=cell_height, color=YELLOW, stroke_width=4)
        scanner.move_to(top_cells[0].get_center())
        self.play(
            FadeIn(idx_0),
            FadeIn(idx_511),
            FadeIn(scanner),
            run_time=1
        )
        # Animate the scanner moving down the entire length
        self.play(
            scanner.animate.move_to(bottom_cells[-1].get_center()),
            rate_func=linear,
            run_time=2.5
        )
        self.play(FadeOut(scanner), run_time=0.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 12.068
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
