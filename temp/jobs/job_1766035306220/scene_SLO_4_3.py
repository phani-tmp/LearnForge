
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
        # Scene 4: Defining the Up-Projection Matrices (W_UK and W_UV) - Part 3
        # 1. Setup Objects
        # ----------------
        # The compressed latent vector node c_KV
        c_kv_node = Circle(radius=0.6, color=YELLOW, fill_opacity=0.5, stroke_width=4)
        c_kv_node.move_to(LEFT * 4)
        c_kv_text = Text("c_KV", font_size=24, color=WHITE).move_to(c_kv_node.get_center())
        c_kv_group = VGroup(c_kv_node, c_kv_text)
        # Function to create matrix grids
        def create_matrix_grid(rows, cols, color, position):
            grid = VGroup()
            for _ in range(rows):
                row_group = VGroup()
                for _ in range(cols):
                    sq = Square(side_length=0.4, color=color, stroke_width=2)
                    row_group.add(sq)
                row_group.arrange(RIGHT, buff=0)
                grid.add(row_group)
            grid.arrange(DOWN, buff=0)
            grid.move_to(position)
            return grid
        # Create Up-Projection Matrices
        # W_UK (Up-Projection for Keys) - Top Branch
        w_uk_grid = create_matrix_grid(4, 4, BLUE, UP * 1.5 + LEFT * 0.5)
        w_uk_label_main = Text("W", font_size=36, color=BLUE).next_to(w_uk_grid, UP, buff=0.2)
        w_uk_label_sub = Text("UK", font_size=20, color=BLUE).next_to(w_uk_label_main, DR, buff=0.05).shift(UP * 0.05)
        w_uk_label = VGroup(w_uk_label_main, w_uk_label_sub)
        # W_UV (Up-Projection for Values) - Bottom Branch
        w_uv_grid = create_matrix_grid(4, 4, GREEN, DOWN * 1.5 + LEFT * 0.5)
        w_uv_label_main = Text("W", font_size=36, color=GREEN).next_to(w_uv_grid, UP, buff=0.2)
        w_uv_label_sub = Text("UV", font_size=20, color=GREEN).next_to(w_uv_label_main, DR, buff=0.05).shift(UP * 0.05)
        w_uv_label = VGroup(w_uv_label_main, w_uv_label_sub)
        # Connection Arrows from c_KV to Matrices
        arrow_to_uk = Arrow(start=c_kv_node.get_right(), end=w_uk_grid.get_left(), color=BLUE, buff=0.2, stroke_width=3)
        arrow_to_uv = Arrow(start=c_kv_node.get_right(), end=w_uv_grid.get_left(), color=GREEN, buff=0.2, stroke_width=3)
        # Output Heads (Ghosted/Translucent)
        # Keys Heads
        keys_heads = VGroup()
        for i in range(4):
            head = Circle(radius=0.25, color=BLUE_A, fill_opacity=0.2, stroke_opacity=0.4)
            keys_heads.add(head)
        keys_heads.arrange(DOWN, buff=0.3)
        keys_heads.move_to(RIGHT * 4 + UP * 1.5)
        # Values Heads
        values_heads = VGroup()
        for i in range(4):
            head = Circle(radius=0.25, color=GREEN_A, fill_opacity=0.2, stroke_opacity=0.4)
            values_heads.add(head)
        values_heads.arrange(DOWN, buff=0.3)
        values_heads.move_to(RIGHT * 4 + DOWN * 1.5)
        # Projection Lines (from Matrix to Heads)
        lines_to_keys = VGroup()
        for head in keys_heads:
            line = Line(w_uk_grid.get_right(), head.get_left(), color=BLUE_E, stroke_width=2)
            line.set_opacity(0.4)
            lines_to_keys.add(line)
        lines_to_values = VGroup()
        for head in values_heads:
            line = Line(w_uv_grid.get_right(), head.get_left(), color=GREEN_E, stroke_width=2)
            line.set_opacity(0.4)
            lines_to_values.add(line)
        # Labels for the heads
        label_keys_heads = Text("Multi-Head Keys", font_size=20, color=BLUE_B).next_to(keys_heads, UP, buff=0.3)
        label_values_heads = Text("Multi-Head Values", font_size=20, color=GREEN_B).next_to(values_heads, UP, buff=0.3)
        # 2. Animations
        # -------------
        # Phase 1: Establish the Compressed Node (2s)
        self.play(
            FadeIn(c_kv_node, scale=0.5),
            Write(c_kv_text),
            run_time=2
        )
        # Phase 2: Branch out to Matrices (4s)
        self.play(
            GrowArrow(arrow_to_uk),
            GrowArrow(arrow_to_uv),
            run_time=1.5
        )
        self.play(
            Create(w_uk_grid),
            Write(w_uk_label),
            Create(w_uv_grid),
            Write(w_uv_label),
            run_time=2.5
        )
        # Phase 3: Flow/Computation Visualization (4s)
        # Create small dots traveling from c_kv through matrices to heads
        dot_k = Dot(color=BLUE_B).move_to(c_kv_node.get_center())
        dot_v = Dot(color=GREEN_B).move_to(c_kv_node.get_center())
        self.add(dot_k, dot_v)
        self.play(
            dot_k.animate.move_to(w_uk_grid.get_center()),
            dot_v.animate.move_to(w_uv_grid.get_center()),
            run_time=1.5,
            rate_func=smooth
        )
        # Flash matrices to indicate computation
        self.play(
            w_uk_grid.animate.set_fill(BLUE, opacity=0.3),
            w_uv_grid.animate.set_fill(GREEN, opacity=0.3),
            run_time=0.5
        )
        self.play(
            w_uk_grid.animate.set_fill(opacity=0),
            w_uv_grid.animate.set_fill(opacity=0),
            run_time=0.5
        )
        # Phase 4: Expansion to Heads (Ghosted) (4s)
        # Move dots to the head positions (splitting them effectively visually)
        self.play(
            Create(lines_to_keys),
            Create(lines_to_values),
            FadeOut(dot_k), # Fade out dots as lines appear
            FadeOut(dot_v),
            run_time=2
        )
        self.play(
            FadeIn(keys_heads, shift=RIGHT * 0.5),
            FadeIn(values_heads, shift=RIGHT * 0.5),
            Write(label_keys_heads),
            Write(label_values_heads),
            run_time=2
        )
        # Phase 5: Hold and emphasize the ghosted nature (3.8s)
        # Gentle pulsing of the ghosted heads to show they are "theoretical" or "calculated"
        self.play(
            keys_heads.animate.set_stroke(opacity=0.8),
            values_heads.animate.set_stroke(opacity=0.8),
            run_time=1.9
        )
        self.play(
            keys_heads.animate.set_stroke(opacity=0.4),
            values_heads.animate.set_stroke(opacity=0.4),
            run_time=1.928
        )
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 17.828
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
