
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("SLO 4: Injecting Order: Sine a", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # 1. Setup: Create a grid representing Word Embeddings
        # 4 rows (Positions/Tokens) x 4 columns (Dimensions)
        rows, cols = 4, 4
        sq_size = 1.2
        grid = VGroup()
        for r in range(rows):
            row_group = VGroup()
            for c in range(cols):
                sq = Square(side_length=sq_size)
                sq.set_stroke(WHITE, 1)
                sq.set_fill(BLUE_E, 0.5)
                # Center grid on screen
                sq.move_to(RIGHT * (c - (cols-1)/2) * sq_size + DOWN * (r - (rows-1)/2) * sq_size)
                row_group.add(sq)
            grid.add(row_group)
        # Labels for positions
        labels = VGroup()
        for r in range(rows):
            lbl = Text(f"Pos {r}", font_size=24, font="Arial").next_to(grid[r][0], LEFT, buff=0.4)
            labels.add(lbl)
        self.play(FadeIn(grid, lag_ratio=0.1), Write(labels), run_time=1.5)
        # 2. Visualizing Positional Encodings as Waves
        # We show waves flowing vertically through specific dimensions (columns)
        # Column 0: High Frequency (Sine)
        # Column 3: Low Frequency (Cosine)
        waves = VGroup()
        dots = VGroup()
        configs = [
            {"col": 0, "freq": 2.5, "color": YELLOW, "func": np.sin},
            {"col": 3, "freq": 0.8, "color": TEAL, "func": np.cos} 
        ]
        for config in configs:
            col_idx = config["col"]
            color = config["color"]
            func = config["func"]
            freq = config["freq"]
            # Calculate wave path points
            col_center_x = grid[0][col_idx].get_center()[0]
            y_start = grid[0][col_idx].get_top()[1] + 0.5
            y_end = grid[-1][col_idx].get_bottom()[1] - 0.5
            path_points = []
            steps = 60
            for i in range(steps + 1):
                alpha = i / steps
                y = y_start + alpha * (y_end - y_start) # Linear interpolation for Y
                phase = alpha * freq * TAU
                x = col_center_x + 0.4 * func(phase) # Oscillate X
                path_points.append([x, y, 0])
            wave = VMobject().set_points_smoothly(path_points)
            wave.set_color(color).set_stroke(width=4)
            waves.add(wave)
            # Create sampling dots at the center of each square in this column
            for r in range(rows):
                center = grid[r][col_idx].get_center()
                dot = Circle(radius=0.15, color=color, fill_opacity=1).move_to(center)
                dots.add(dot)
        # Animate waves appearing and "sampling" positions
        self.play(Create(waves), run_time=2)
        self.play(FadeIn(dots, scale=0.5), run_time=1.0)
        # 3. Injecting Order (Addition)
        # The dots (positional information) merge into the embeddings
        anims = []
        for config in configs:
            col = config["col"]
            color = config["color"]
            for r in range(rows):
                # Animate the square changing color to represent embedding + PE
                anims.append(grid[r][col].animate.set_fill(color, opacity=0.8))
        self.play(
            FadeOut(waves),
            FadeOut(dots),
            *anims,
            run_time=1.5
        )
        # 4. Final Annotation
        title = Text("Positional Encoding Injected", font_size=36)
        title.next_to(grid, UP, buff=0.5)
        self.play(Write(title), run_time=1.0)
        self.wait(2)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
