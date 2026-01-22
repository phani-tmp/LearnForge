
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
        # --- Setup & Style ---
        # Duration: ~13.772 seconds
        # Style: Clean, geometric, 3b1b style
        # No LaTeX allowed.
        # Colors
        color_input = BLUE
        color_static = GREY
        color_matrix = GREEN
        color_rope = YELLOW
        # --- 1. Create Objects ---
        # Input h_t
        input_circle = Circle(radius=0.5, color=color_input, fill_opacity=0.2)
        input_label_main = Text("h", font_size=36, color=WHITE)
        input_label_sub = Text("t", font_size=24, color=WHITE).next_to(input_label_main, DR, buff=0.02).shift(UP*0.1)
        input_group = VGroup(input_circle, input_label_main, input_label_sub).to_edge(LEFT, buff=1.5)
        # Top Branch (Static/Compressed c_KV) - Context from previous logic
        # Represented as a compressed block
        static_rect = Rectangle(height=0.6, width=1.0, color=color_static, fill_opacity=0.3)
        static_label_main = Text("c", font_size=30, color=color_static)
        static_label_sub = Text("KV", font_size=20, color=color_static).next_to(static_label_main, DR, buff=0.02).shift(UP*0.05)
        static_group = VGroup(static_rect, static_label_main, static_label_sub).move_to(input_group.get_center() + UP*2 + RIGHT*3)
        path_static = Line(input_group.get_right(), static_group.get_left(), color=color_static, stroke_width=2)
        # Bottom Branch (Matrix W_KR)
        # Visual: A grid rect
        matrix_rect = Rectangle(height=1.5, width=1.5, color=color_matrix)
        grid_lines = VGroup()
        for i in range(1, 4):
            # Vertical lines
            grid_lines.add(Line(matrix_rect.get_top() + LEFT*0.375*i + RIGHT*0.75, matrix_rect.get_bottom() + LEFT*0.375*i + RIGHT*0.75, color=color_matrix, stroke_opacity=0.5))
            # Horizontal lines
            grid_lines.add(Line(matrix_rect.get_left() + UP*0.375*i + DOWN*0.75, matrix_rect.get_right() + UP*0.375*i + DOWN*0.75, color=color_matrix, stroke_opacity=0.5))
        matrix_label_main = Text("W", font_size=36, color=color_matrix)
        matrix_label_sub = Text("KR", font_size=24, color=color_matrix).next_to(matrix_label_main, DR, buff=0.02).shift(UP*0.1)
        matrix_label = VGroup(matrix_label_main, matrix_label_sub).next_to(matrix_rect, UP)
        matrix_group = VGroup(matrix_rect, grid_lines, matrix_label).move_to(input_group.get_center() + DOWN*1.5 + RIGHT*3)
        path_rope = Arrow(input_group.get_right(), matrix_group.get_left(), color=color_input, buff=0.1)
        # Output (RoPE Key k_R)
        # Visual: A vector with a spiral around it to denote rotation
        rope_start = matrix_group.get_right() + RIGHT*0.5
        rope_end = rope_start + RIGHT*2.5
        rope_arrow = Arrow(rope_start, rope_end, color=color_rope, buff=0)
        # Create a spiral curve around the arrow axis
        # Parametric curve: x moves along line, y/z rotate
        # Since 2D, we simulate 3D spiral with sine wave amplitude modulation or just a 2D spiral
        def spiral_func(t):
            # t goes from 0 to 1
            x = 2.5 * t
            y = 0.3 * np.sin(10 * t * np.pi) # High frequency oscillation
            return np.array([x, y, 0])
        rope_spiral = ParametricFunction(spiral_func, t_range=[0, 1], color=color_rope).next_to(rope_start, RIGHT, buff=0).shift(LEFT*0.1) # Align with arrow start
        # Label
        rope_label_main = Text("k", font_size=36, color=color_rope)
        rope_label_sub = Text("R", font_size=24, color=color_rope).next_to(rope_label_main, DR, buff=0.02).shift(UP*0.1)
        rope_label = VGroup(rope_label_main, rope_label_sub).next_to(rope_arrow, UP)
        rope_group = VGroup(rope_arrow, rope_spiral, rope_label)
        # --- 2. Animation Sequence ---
        # Initial State: Input and Static Branch exist (0s - 2s)
        self.add(input_group)
        self.play(
            Create(path_static),
            FadeIn(static_group),
            run_time=2.0
        )
        # Narration: "However, we cannot compress..."
        # Action: Branch out to W_KR (2s - 5s)
        self.play(
            GrowArrow(path_rope),
            FadeIn(matrix_group),
            run_time=3.0
        )
        # Narration: "This leads to De-coupled RoPE..."
        # Action: Data passes through matrix (5s - 8s)
        processing_dot = Dot(color=color_input).move_to(path_rope.get_start())
        self.play(MoveAlongPath(processing_dot, path_rope), run_time=1.0)
        self.remove(processing_dot)
        # Flash the matrix to show computation
        self.play(
            matrix_rect.animate.set_fill(color_matrix, opacity=0.5),
            rate_func=there_and_back,
            run_time=0.5
        )
        # Output emergence (8s - 10s)
        self.play(
            GrowArrow(rope_arrow),
            Create(rope_spiral),
            Write(rope_label),
            run_time=2.0
        )
        # Narration: "...handling the rotary positional embeddings separately..."
        # Action: Rotate the spiral/arrow to emphasize dynamic nature vs static c_KV
        # (10s - 13.772s)
        # Create a rotation animation loop
        # We rotate the spiral around the arrow's axis (visually just phase shifting the sine wave or rotating the object)
        # Simpler: Rotate the spiral object in 2D to look active
        rotation_center = rope_arrow.get_center()
        # Visual distinction:
        # Highlight Static box (Grey) -> No motion
        # Highlight RoPE vector (Yellow) -> Motion
        box_highlight = SurroundingRectangle(static_group, color=RED, buff=0.1)
        self.play(
            Create(box_highlight),
            run_time=1.0
        )
        # Rotate the spiral "around" the vector (simulated by transforming phase or rotating)
        # Here we just rotate the VGroup slightly to show it's "alive"
        self.play(
            Rotate(rope_spiral, angle=PI, axis=RIGHT, about_point=rope_arrow.get_center()),
            FadeOut(box_highlight),
            run_time=2.77
        )
        # Final hold
        self.wait(1.0)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 13.772
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
