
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
    from manim_chemistry import *
except ImportError:
    pass
try:
    from manim_ml.neural_network import NeuralNetwork, FeedForwardLayer
except ImportError:
    pass

class MyScene(MovingCameraScene):
    def construct(self):
        # Header setup
        header = Text("SLO 1: The Limitation of Recur", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Setup the GPU Grid (Background) representing 1000 cores
        # 20 rows * 50 cols = 1000 squares
        rows, cols = 20, 50
        gpu_cores = VGroup()
        for _ in range(rows * cols):
            core = Square(side_length=0.12, stroke_width=0.5, stroke_color=GREY_E)
            core.set_fill(BLACK, opacity=0.5)
            gpu_cores.add(core)
        gpu_cores.arrange_in_grid(rows, cols, buff=0.02)
        gpu_cores.to_edge(DOWN, buff=0.5)
        # Label for GPU
        gpu_label = Text("GPU Grid (1000 Cores)", font_size=20, color=GREY_B)
        gpu_label.next_to(gpu_cores, UP, buff=0.1)
        # Setup Input Vectors (Foreground)
        # 5 vectors, each representing a 4x1 column
        vectors = VGroup()
        vector_labels = VGroup()
        for i in range(5):
            # Container
            box = Rectangle(height=2.0, width=0.6, color=GREY, stroke_width=2)
            box.set_fill(GREY_E, opacity=0.8)
            # Internal elements (4 dimensions)
            elements = VGroup(*[
                Circle(radius=0.08, color=GREY_B, fill_opacity=0.5) 
                for _ in range(4)
            ]).arrange(DOWN, buff=0.25)
            vec_group = VGroup(box, elements)
            vectors.add(vec_group)
            # Label x_1, x_2, etc.
            label = Text(f"x{i+1}", font_size=24, color=WHITE).next_to(box, DOWN)
            vector_labels.add(label)
        vectors.arrange(RIGHT, buff=1.8).shift(UP * 1.0)
        vector_labels.arrange(RIGHT, buff=1.8).next_to(vectors, DOWN, buff=0.2)
        # Title
        title = Text("Sequential Processing (RNN)", font_size=32, color=BLUE)
        title.to_edge(UP, buff=0.5)
        # Initial Animation: Scene Setup
        self.play(
            FadeIn(gpu_cores),
            Write(gpu_label),
            FadeIn(vectors),
            Write(vector_labels),
            Write(title),
            run_time=2
        )
        # Processing Loop
        # We will simulate the "Domino Effect"
        arrows = VGroup()
        h_labels = VGroup()
        # Initial hidden state arrow entering first vector
        start_arrow = Arrow(
            start=vectors[0].get_left() + LEFT, 
            end=vectors[0].get_left(), 
            buff=0.1, 
            color=YELLOW
        )
        h_start = Text("h0", font_size=16, color=YELLOW).next_to(start_arrow, UP, buff=0.05)
        self.play(GrowArrow(start_arrow), FadeIn(h_start), run_time=1)
        for i in range(5):
            current_vec = vectors[i]
            current_box = current_vec[0]
            current_dots = current_vec[1]
            # 1. VISUALIZE COMPUTATION: Light up ONE GPU core
            # We pick a specific core to show single-threaded nature
            active_core_idx = 425 + i * 2  # Arbitrary indices near center
            active_core = gpu_cores[active_core_idx]
            # 2. ACTIVATE VECTOR: Turn Blue/Teal
            self.play(
                active_core.animate.set_fill(YELLOW, opacity=1).set_stroke(WHITE),
                current_box.animate.set_stroke(BLUE).set_fill(BLUE_E, opacity=0.5),
                current_dots.animate.set_color(BLUE_B).set_fill(opacity=1),
                run_time=0.5
            )
            # 3. SHOW DEPENDENCY: Create Arrow to next step (if not last)
            if i < 4:
                next_vec = vectors[i+1]
                # Curved arrow from top of current to top of next
                # Simulating passing the hidden state
                arrow = Arrow(
                    start=current_vec.get_right(),
                    end=next_vec.get_left(),
                    buff=0.1,
                    color=YELLOW,
                    max_tip_length_to_length_ratio=0.15
                )
                h_text = Text("h", font_size=18, color=YELLOW)
                # Animate the arrow growing and the 'h' moving along it
                # This is the "unlocking" mechanism
                self.play(
                    Create(arrow),
                    MoveAlongPath(h_text, Line(current_vec.get_right(), next_vec.get_left())),
                    run_time=1.2,
                    rate_func=linear
                )
                arrows.add(arrow)
                h_labels.add(h_text)
            # 4. RELEASE RESOURCE: Dim the GPU core
            self.play(
                active_core.animate.set_fill(BLACK, opacity=0.5).set_stroke(GREY_E),
                run_time=0.3
            )
        # Conclusion: Highlight the wasted potential
        # Flash the grid red briefly to show what COULD have been used
        wasted_text = Text("Parallelization Impossible", font_size=36, color=RED)
        wasted_text.move_to(gpu_cores.get_center())
        # Create a rectangle framing the empty grid
        highlight_rect = Rectangle(width=gpu_cores.width + 0.2, height=gpu_cores.height + 0.2, color=RED)
        highlight_rect.move_to(gpu_cores.get_center())
        self.play(
            FadeOut(h_labels),
            FadeOut(h_start),
            title.animate.set_color(GREY),
            vectors.animate.set_opacity(0.5),
            Create(highlight_rect),
            Write(wasted_text),
            run_time=2
        )
        self.wait(1)
        
        # Dynamic Duration Hold
        # We wait for the specific audio duration passed by the engine
        self.wait(16.096)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
