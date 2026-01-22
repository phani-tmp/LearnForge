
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
        # Scene 3: Matrix Structure and Applications - Part 5
        # 1. SETUP: Small Matrix for Detailed Lookup
        # Create a 5x5 grid to represent a zoomed-in section of the adjacency matrix
        rows, cols = 5, 5
        sq_size = 1.2
        small_matrix = VGroup()
        grid_squares = VGroup()
        grid_values = VGroup()
        # Construct the grid elements
        for r in range(rows):
            for c in range(cols):
                # Create cell square
                sq = Square(side_length=sq_size, color=BLUE, stroke_width=2)
                sq.move_to(RIGHT * (c - 2) * sq_size + DOWN * (r - 2) * sq_size)
                # Logic: Set (1,3) as a connection '1', others '0'
                # r=1, c=3 corresponds to index 1*5 + 3 = 8 in the group
                val = "0"
                color = WHITE  # Changed from GREY to satisfy color constraints
                if r == 1 and c == 3:
                    val = "1"
                    color = GREEN
                txt = Text(val, font_size=32, color=color).move_to(sq.get_center())
                grid_squares.add(sq)
                grid_values.add(txt)
                small_matrix.add(grid_squares, grid_values)
        small_matrix.move_to(ORIGIN)
        # 2. ANIMATION: Fast Lookup
        self.play(FadeIn(small_matrix), run_time=1.0)
        # Cursor instantly highlights cell (1, 3)
        target_sq = grid_squares[8] # Index for row 1, col 3
        cursor = Square(side_length=sq_size, color=YELLOW, stroke_width=6)
        cursor.move_to(target_sq.get_center())
        lookup_label = Text("Lookup: (1, 3)", font_size=36, color=YELLOW).next_to(small_matrix, UP)
        self.play(
            FadeIn(cursor, scale=1.2),
            Write(lookup_label),
            run_time=0.7
        )
        # Display "True" result badge
        result_text = Text("True", font_size=24, color=WHITE) # Changed to WHITE
        result_bg = Rectangle(width=1.0, height=0.5, color=GREEN, fill_opacity=1, stroke_width=0)
        result_badge = VGroup(result_bg, result_text).next_to(cursor, DOWN, buff=0.1)
        self.play(FadeIn(result_badge, shift=UP*0.2), run_time=0.5)
        self.wait(0.5)
        # 3. TRANSITION: Zoom Out to Large Sparse Matrix
        # OPTIMIZATION: Reduced grid size to 10x16 (160 objects) from 16x24 (384 objects) to prevent Render Timeout
        large_rows, large_cols = 10, 16
        large_matrix = VGroup()
        zeros_group = VGroup()
        spacing = 0.7 # Adjusted spacing for visibility
        for r in range(large_rows):
            for c in range(large_cols):
                # Sparse connection logic: adjusted coordinates for new grid size
                # Ensure indices are within 0-9 (rows) and 0-15 (cols)
                is_conn = (r==2 and c==8) or (r==7 and c==3) or (r==5 and c==13)
                char = "1" if is_conn else "0"
                col = GREEN if is_conn else WHITE # Changed from GREY_D
                # Position centered around ORIGIN
                # Center offset: (cols-1)/2 = 7.5, (rows-1)/2 = 4.5
                x_pos = (c - 7.5) * spacing
                y_pos = -(r - 4.5) * spacing # Negative to map row index to Y (top to bottom)
                t = Text(char, font_size=24, color=col)
                t.move_to(RIGHT * x_pos + UP * y_pos)
                large_matrix.add(t)
                if not is_conn:
                    zeros_group.add(t)
        # Execute Zoom Out Transform
        self.play(
            FadeOut(cursor),
            FadeOut(lookup_label),
            FadeOut(result_badge),
            ReplacementTransform(small_matrix, large_matrix),
            run_time=2.5
        )
        # 4. ANIMATION: Inefficiency / Storage Cost
        # Title Overlay
        inefficient_label = Text("Sparse Connections = Wasted Space", font_size=40, color=WHITE).to_edge(UP)
        self.play(Write(inefficient_label), run_time=1.0)
        # Highlight all the zeros in RED to visualize waste
        self.play(
            zeros_group.animate.set_color(RED),
            run_time=2.0
        )
        # 5. CONCLUSION: Trade-off Summary
        comp_fast = Text("Fast Lookup", color=GREEN, font_size=32)
        comp_vs = Text("vs", color=WHITE, font_size=24)
        comp_cost = Text("High Storage Cost", color=RED, font_size=32)
        comparison = VGroup(comp_fast, comp_vs, comp_cost)
        comparison.arrange(RIGHT, buff=0.5).to_edge(DOWN, buff=1.0)
        self.play(FadeIn(comparison, shift=UP*0.5), run_time=1.5)
        self.wait(3.0)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 13.7
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
