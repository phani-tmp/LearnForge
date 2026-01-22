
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
        # Scene 6: Optimization: Absorbed Matrix Multiplications (W_UQ and W_UK) - Part 4
        # Focus: Visualizing the "Naive" Up-Projection and the threat of data expansion.
        # 1. Setup Compressed Vectors (c_Q and c_KV)
        # Represents the low-rank compressed state from previous steps
        c_q_box = Rectangle(height=1.5, width=0.5, color=TEAL, fill_opacity=0.5)
        c_q_label = Text("c_Q", font_size=24).next_to(c_q_box, DOWN)
        c_q_group = VGroup(c_q_box, c_q_label).move_to(LEFT * 3 + DOWN * 2.5)
        c_kv_box = Rectangle(height=1.5, width=0.5, color=BLUE, fill_opacity=0.5)
        c_kv_label = Text("c_KV", font_size=24).next_to(c_kv_box, DOWN)
        c_kv_group = VGroup(c_kv_box, c_kv_label).move_to(RIGHT * 3 + DOWN * 2.5)
        # 2. Setup Ghost Matrices (W_UQ and W_UK)
        # These represent the projection weights needed to go back to full dimension
        def create_grid_matrix(rows, cols, size, color, label_text):
            grid = VGroup()
            rect = Rectangle(height=size, width=size, color=color, stroke_opacity=0.4)
            grid.add(rect)
            # Add grid lines
            step = size / rows
            for i in range(1, rows):
                # Horizontal
                grid.add(Line(
                    start=rect.get_corner(UL) + DOWN * i * step,
                    end=rect.get_corner(UR) + DOWN * i * step,
                    color=color, stroke_opacity=0.4
                ))
                # Vertical
                grid.add(Line(
                    start=rect.get_corner(UL) + RIGHT * i * step,
                    end=rect.get_corner(DL) + RIGHT * i * step,
                    color=color, stroke_opacity=0.4
                ))
            label = Text(label_text, font_size=32, color=color).next_to(rect, RIGHT)
            return VGroup(grid, label)
        w_uq_group = create_grid_matrix(4, 4, 2.0, GREY_A, "W-UQ")
        w_uq_group.next_to(c_q_group, UP, buff=1.0)
        w_uk_group = create_grid_matrix(4, 4, 2.0, GREY_A, "W-UK")
        w_uk_group.next_to(c_kv_group, UP, buff=1.0)
        # 3. Setup The "Naive Expansion" Result
        # Huge matrices representing the return to d_model dimension (Expensive!)
        def create_dense_data(rows, cols, width, height, color):
            # Create a dense grid of dots/squares
            group = VGroup()
            box = Rectangle(width=width, height=height, color=color, stroke_opacity=0.8)
            # Fill with small dots to represent data points
            for x in range(rows):
                for y in range(cols):
                    dot = Circle(radius=0.05, color=color, fill_opacity=0.6, stroke_opacity=0)
                    # Map x,y to position within box
                    x_pos = box.get_left()[0] + (x + 0.5) * (width/rows)
                    y_pos = box.get_top()[1] - (y + 0.5) * (height/cols)
                    dot.move_to([x_pos, y_pos, 0])
                    group.add(dot)
            border = Rectangle(width=width, height=height, color=color)
            return VGroup(border, group)
        # These will appear above the W matrices
        full_q = create_dense_data(8, 12, 2.5, 3.5, RED_D)
        full_q.next_to(w_uq_group, UP, buff=0.5)
        full_k = create_dense_data(8, 12, 2.5, 3.5, RED_D)
        full_k.next_to(w_uk_group, UP, buff=0.5)
        # Labels for the expensive result
        expensive_label_q = Text("Full Size Q", font_size=20, color=RED).next_to(full_q, UP)
        expensive_label_k = Text("Full Size K", font_size=20, color=RED).next_to(full_k, UP)
        # Arrows indicating the flow
        arrow_q = Arrow(start=c_q_box.get_top(), end=w_uq_group[0].get_bottom(), color=WHITE, buff=0.1)
        arrow_q_extend = Arrow(start=w_uq_group[0].get_top(), end=full_q.get_bottom(), color=RED, buff=0.1)
        arrow_k = Arrow(start=c_kv_box.get_top(), end=w_uk_group[0].get_bottom(), color=WHITE, buff=0.1)
        arrow_k_extend = Arrow(start=w_uk_group[0].get_top(), end=full_k.get_bottom(), color=RED, buff=0.1)
        # 4. Animation Sequence
        # Start with compressed vectors
        self.play(
            FadeIn(c_q_group, shift=UP),
            FadeIn(c_kv_group, shift=UP),
            run_time=2
        )
        self.wait(0.5)
        # Introduce the Up-Projection Matrices (Ghostly)
        self.play(
            FadeIn(w_uq_group, shift=UP),
            FadeIn(w_uk_group, shift=UP),
            Create(arrow_q),
            Create(arrow_k),
            run_time=3
        )
        # Narration: "In a naive implementation, this would expand..."
        # Animate the expansion arrows turning Red and growing
        self.play(
            GrowArrow(arrow_q_extend),
            GrowArrow(arrow_k_extend),
            run_time=2
        )
        # Show the massive data explosion
        self.play(
            FadeIn(full_q, scale=0.5),
            FadeIn(full_k, scale=0.5),
            Write(expensive_label_q),
            Write(expensive_label_k),
            run_time=3
        )
        # Emphasize the cost (Red pulsing)
        self.play(
            full_q[1].animate.set_color(RED_A),
            full_k[1].animate.set_color(RED_A),
            run_time=1
        )
        self.play(
            full_q[1].animate.set_color(RED_D),
            full_k[1].animate.set_color(RED_D),
            run_time=1
        )
        # Add a warning text about complexity
        warning_text = Text("Expensive Memory & Compute!", color=RED, font_size=36)
        warning_text.move_to(ORIGIN) # Center screen
        # Create a background for text to ensure readability
        bg_rect = Rectangle(width=10, height=1.5, color=BLACK, fill_color=BLACK, fill_opacity=0.8)
        bg_group = VGroup(bg_rect, warning_text).move_to(UP * 0.5)
        self.play(FadeIn(bg_group), run_time=1.5)
        self.wait(5) # Hold to fill time and let viewer absorb the "problem"
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 19.892
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
