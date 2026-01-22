
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("Scene 2: Visualize the mathema", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Setup the grid representing the Attention Matrix (3x3 for simplicity)
        grid = VGroup()
        for i in range(3):
            for j in range(3):
                sq = Square(side_length=1.5)
                sq.set_stroke(WHITE, width=2)
                sq.set_fill(BLACK, opacity=0) # Initially empty
                grid.add(sq)
        grid.arrange_in_grid(rows=3, cols=3, buff=0.1)
        # Labels for Q (Queries) and K (Keys)
        label_q = Text("Queries", color=BLUE, font_size=36).next_to(grid, LEFT, buff=1)
        label_k = Text("Keys", color=GREEN, font_size=36).next_to(grid, UP, buff=1)
        # Arrows indicating the flow of matrix multiplication
        arrows_q = VGroup(*[Arrow(start=label_q.get_right(), end=grid[i*3].get_left(), color=BLUE, buff=0.2) for i in range(3)])
        arrows_k = VGroup(*[Arrow(start=label_k.get_bottom(), end=grid[i].get_top(), color=GREEN, buff=0.2) for i in range(3)])
        # Explanatory text
        step_text = Text("Matrix Multiplication", font_size=48, color=WHITE).to_edge(DOWN)
        # 1. visual setup (2 seconds)
        self.play(
            Create(grid),
            Write(label_q),
            Write(label_k),
            run_time=1.5
        )
        # 2. Visualize the flow (Dot Product) (2 seconds)
        self.play(
            GrowFromPoint(arrows_q, label_q.get_center()),
            GrowFromPoint(arrows_k, label_k.get_center()),
            Write(step_text),
            run_time=1.5
        )
        # 3. Softmax / Heatmap transformation (2.5 seconds)
        # Define heatmap colors: Diagonal is RED (high attention), others BLUE/YELLOW
        heatmap_colors = [
            RED, YELLOW, BLUE,
            BLUE, RED, BLUE,
            YELLOW, BLUE, RED
        ]
        # Create the glowing state
        glow_anims = []
        for index, sq in enumerate(grid):
            target_color = heatmap_colors[index]
            # Transform to filled square with color
            glow_anims.append(sq.animate.set_fill(target_color, opacity=0.8).set_stroke(target_color, width=4))
        new_text = Text("Softmax Heatmap", font_size=48, color=YELLOW).to_edge(DOWN)
        self.play(
            *glow_anims,
            Transform(step_text, new_text),
            FadeOut(arrows_q),
            FadeOut(arrows_k),
            run_time=2.5
        )
        self.wait(1)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
