
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("SLO 10: The Position-wise Feed", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # 1. Setup Scene Elements
        # Equation at the top
        equation = Text("ReLU(xW1 + b)W2", font_size=40)
        equation.to_edge(UP)
        # Grid creation (using Lines to strictly follow allowed objects)
        # We create a dense grid to allow bending during ReLU
        grid = VGroup()
        grid_range = range(-6, 7)
        # Create grid lines
        for i in grid_range:
            # Vertical lines
            v_line = Line(start=np.array([i, -6, 0]), end=np.array([i, 6, 0]), stroke_width=1)
            v_line.set_color(GREY)
            v_line.set_opacity(0.3)
            v_line.insert_n_curves(30) # Add points to allow non-linear bending
            grid.add(v_line)
            # Horizontal lines
            h_line = Line(start=np.array([-6, i, 0]), end=np.array([6, i, 0]), stroke_width=1)
            h_line.set_color(GREY)
            h_line.set_opacity(0.3)
            h_line.insert_n_curves(30)
            grid.add(h_line)
        # Axes
        axes = Axes(
            x_range=[-6, 6], 
            y_range=[-6, 6], 
            x_length=8, 
            y_length=8,
            axis_config={"include_tip": False, "stroke_opacity": 0.5}
        )
        # We must insert curves into axes lines manually if we want them to bend,
        # but Axes is a complex mobject. We'll rely on the grid for the main visual effect.
        # 5 Distinct Colored Vectors (Word Embeddings)
        # Define start directions
        vec_coords = [
            [2, 1, 0],    # Vector 1
            [-1, 2, 0],   # Vector 2
            [-2, -1, 0],  # Vector 3
            [1, -2, 0],   # Vector 4
            [2, -1, 0]    # Vector 5
        ]
        colors = [BLUE, TEAL, GREEN, YELLOW, MAROON]
        vectors = VGroup()
        for coord, color in zip(vec_coords, colors):
            vec = Arrow(start=ORIGIN, end=np.array(coord), buff=0, color=color, stroke_width=4)
            # Important: subdivide the arrow path so it can bend during ReLU
            vec.insert_n_curves(20)
            vectors.add(vec)
        # Group everything that will be transformed
        transform_group = VGroup(grid, vectors)
        # Add to scene
        self.add(equation, axes, transform_group)
        self.wait(1)
        # 2. Transformation 1: Linear Expansion + Shear + Bias (xW1 + b)
        # Matrix M1: Expands and shears
        # Bias: Shifts origin to ensure some parts go negative
        def func_w1(p):
            x, y, z = p
            # Linear transform:
            # x' = 1.2x + 0.4y
            # y' = 0.2x + 1.1y
            new_x = 1.2 * x + 0.4 * y
            new_y = 0.2 * x + 1.1 * y
            # Bias shift (move left and down to push some vectors into negative quadrants)
            new_x -= 1.5
            new_y -= 1.0
            return np.array([new_x, new_y, z])
        # Highlight W1 part of equation
        w1_label = Text("xW1 + b", font_size=30, color=BLUE).next_to(equation, DOWN)
        self.play(FadeIn(w1_label, shift=DOWN), run_time=0.5)
        self.play(
            ApplyPointwiseFunction(func_w1, transform_group),
            run_time=4
        )
        self.wait(0.5)
        self.play(FadeOut(w1_label), run_time=0.5)
        # 3. Transformation 2: ReLU (Non-linear)
        # Folds negative quadrants flat against the axes
        def func_relu(p):
            x, y, z = p
            # ReLU logic: max(0, x), max(0, y)
            return np.array([max(0, x), max(0, y), z])
        # Highlight ReLU part
        relu_label = Text("ReLU Activation", font_size=30, color=YELLOW).next_to(equation, DOWN)
        self.play(FadeIn(relu_label, shift=DOWN), run_time=0.5)
        self.play(
            ApplyPointwiseFunction(func_relu, transform_group),
            run_time=4
        )
        self.wait(0.5)
        self.play(FadeOut(relu_label), run_time=0.5)
        # 4. Transformation 3: Linear Rotation + Shear (W2)
        # Matrix M2
        def func_w2(p):
            x, y, z = p
            # Linear transform on the folded space
            # x' = 0.8x - 0.5y
            # y' = 0.5x + 0.8y
            new_x = 0.8 * x - 0.5 * y
            new_y = 0.5 * x + 0.8 * y
            return np.array([new_x, new_y, z])
        # Highlight W2 part
        w2_label = Text("Output Projection W2", font_size=30, color=GREEN).next_to(equation, DOWN)
        self.play(FadeIn(w2_label, shift=DOWN), run_time=0.5)
        self.play(
            ApplyPointwiseFunction(func_w2, transform_group),
            run_time=4
        )
        # Final hold
        self.wait(0.5)
        
        # Dynamic Duration Hold
        # We wait for the specific audio duration passed by the engine
        self.wait(16.503999999999998)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
