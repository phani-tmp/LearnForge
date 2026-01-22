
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
try:
    from manim_chemistry import *
except ImportError:
    pass

class MyScene(MovingCameraScene):
    def construct(self):
        # NO HEADER - Handled by UI
        
        # Main Content
        # 1. Setup Layout
        separator = Line(UP * 3.5, DOWN * 3.5, color=GREY)
        left_center = LEFT * 3.5
        right_center = RIGHT * 3.5
        # Title / Overlay Text
        title_text = Text("Variance Reduction", font_size=48, color=YELLOW)
        title_text.to_edge(UP)
        # 2. Define Data (Sine wave with noise)
        # Using standard lists to avoid external dependencies
        x_values = [0.0, 0.7, 1.4, 2.1, 2.8, 3.5, 4.2, 4.9, 5.6, 6.3]
        true_y = [math.sin(x) for x in x_values]
        # Specific noise to make it look jagged
        noise = [0.0, 0.6, -0.4, 0.7, -0.3, 0.5, -0.6, 0.4, -0.2, 0.0]
        noisy_y = [t + n for t, n in zip(true_y, noise)]
        # 3. Create Axes (Manual construction to avoid LaTeX)
        def create_graph_setup(center_point, label_str):
            # Axis lines
            x_axis = Line(LEFT * 2.5, RIGHT * 2.5).move_to(center_point + DOWN * 1.5)
            y_axis = Line(DOWN * 1.5, UP * 1.5).move_to(center_point + LEFT * 2.5)
            # Label
            label = Text(label_str, font_size=24).next_to(x_axis, DOWN)
            return VGroup(x_axis, y_axis, label)
        left_setup = create_graph_setup(left_center, "Single Tree (Overfitting)")
        right_setup = create_graph_setup(right_center, "Random Forest (Consensus)")
        # 4. Create Visual Elements for Left (Overfitting)
        # Map data to scene coordinates relative to left_center
        # Scale: x: 0->6 maps to width 5, y: -1.5->1.5 maps to height 3
        def get_coords(x, y, center, x_min=0, x_max=6.3, y_min=-1.5, y_max=1.5):
            x_pos = (x - x_min) / (x_max - x_min) * 5 - 2.5
            y_pos = (y - y_min) / (y_max - y_min) * 3 - 1.5
            return center + RIGHT * x_pos + UP * y_pos
        left_dots = VGroup()
        left_line_points = []
        for x, y in zip(x_values, noisy_y):
            pt = get_coords(x, y, left_center)
            left_dots.add(Dot(pt, color=WHITE, radius=0.06))
            left_line_points.append(pt)
        # Create the jagged line
        jagged_path = VMobject(color=RED, stroke_width=4)
        jagged_path.set_points_as_corners(left_line_points)
        # 5. Create Visual Elements for Right (Forest)
        right_dots = VGroup()
        right_smooth_points = []
        for x, y in zip(x_values, true_y): # Using true_y for the smooth curve
            # Add dots based on NOISY data (same data input)
            pt_noisy = get_coords(x, noisy_y[x_values.index(x)], right_center)
            right_dots.add(Dot(pt_noisy, color=WHITE, radius=0.06))
            # Calculate smooth path points
            pt_smooth = get_coords(x, y, right_center)
            right_smooth_points.append(pt_smooth)
        # The smooth consensus curve
        smooth_path = VMobject(color=GREEN, stroke_width=4)
        smooth_path.set_points_smoothly(right_smooth_points)
        # Generate "Ghost" trees (individual noisy trees in the forest)
        ghost_trees = VGroup()
        for offset in [0.2, -0.2, 0.1]:
            ghost_points = []
            for i, pt in enumerate(left_line_points):
                # Shift relative to right center and add some variation
                base = get_coords(x_values[i], noisy_y[i], right_center)
                # Add artificial variance for visualization
                if i % 2 == 0:
                    mod = UP * offset
                else:
                    mod = DOWN * offset
                ghost_points.append(base + mod)
            ghost_line = VMobject(color=BLUE_E, stroke_width=2, stroke_opacity=0.5)
            ghost_line.set_points_as_corners(ghost_points)
            ghost_trees.add(ghost_line)
        # 6. Animation Sequence (Total ~15.4s)
        # 0s - 2s: Setup
        self.play(
            Create(separator),
            Create(left_setup),
            Create(right_setup),
            run_time=2
        )
        # 2s - 6s: Left Side (Overfitting)
        self.play(FadeIn(left_dots), run_time=1)
        self.play(Create(jagged_path), run_time=3)
        # Narration: "...individual decision trees often overfit..."
        # 6s - 12s: Right Side (Forest)
        self.play(FadeIn(right_dots), run_time=1)
        # Show individual trees briefly to imply "ensemble"
        self.play(Create(ghost_trees), run_time=2)
        self.wait(0.5)
        # Transform chaos into order (Average)
        self.play(
            FadeOut(ghost_trees),
            Create(smooth_path),
            run_time=2.5
        )
        # Narration: "...averaging these results... cancels out errors..."
        # 12s - 15.4s: Conclusion / Overlay
        # Highlight the difference
        box_left = SurroundingRectangle(left_setup, color=RED, buff=0.2)
        box_right = SurroundingRectangle(right_setup, color=GREEN, buff=0.2)
        self.play(
            Create(box_left),
            Create(box_right),
            Write(title_text),
            run_time=2
        )
        self.wait(1.4)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 15.404
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
