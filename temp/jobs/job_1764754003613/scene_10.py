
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
        # Header setup
        header = Text("SLO 10: Multi-Head Attention: ", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Setup Camera for 3D view
        self.set_camera_orientation(phi=70 * DEGREES, theta=-30 * DEGREES)
        # ---------------------------------------------------------
        # PHASE 1: THE BOTTLENECK (0s - 4s)
        # ---------------------------------------------------------
        # Create Axes
        axes = ThreeDAxes(x_range=[-3, 3], y_range=[-3, 3], z_range=[-3, 3])
        axes.scale(0.8)
        # The "Complex" 3D Vector (White, Glowing)
        vec_start = axes.c2p(0, 0, 0)
        vec_end = axes.c2p(2, 2, 2)
        complex_vector = Arrow(vec_start, vec_end, color=WHITE, buff=0)
        complex_vector.set_stroke(width=6, opacity=1)
        # The "Flattened" 1D Representation (Grey)
        flat_end = axes.c2p(2, 0, 0)
        flat_vector = Arrow(vec_start, flat_end, color=GREY, buff=0)
        # Text: Single Head Limit
        text_limit = Text("Single Head: Compressed", font_size=24, color=GREY)
        text_limit.to_corner(UL)
        # Animation: Show 3D then Flatten
        self.add(axes, complex_vector)
        self.wait(0.5)
        self.play(
            Transform(complex_vector, flat_vector),
            FadeIn(text_limit),
            run_time=2.5
        )
        self.wait(0.5)
        # ---------------------------------------------------------
        # PHASE 2: SPLIT AND TRANSFORM (4s - 9s)
        # ---------------------------------------------------------
        # Remove axes for cleaner view of the mechanism
        self.play(FadeOut(axes), FadeOut(text_limit), run_time=0.5)
        # Create 4 Copies of the vector
        # Colors: Cyan (TEAL), Magenta (MAROON/RED), Yellow (YELLOW), Black (GREY)
        colors = [TEAL, RED, YELLOW, GREY]
        vectors = VGroup(*[
            Arrow(ORIGIN, RIGHT * 1.5, color=c, buff=0).shift(LEFT * 4 + UP * (1.5 - i)) 
            for i, c in enumerate(colors)
        ])
        # Create 4 Transformation Matrices (4x4 Grids of Squares)
        matrices = VGroup()
        for i in range(4):
            # Build a 4x4 grid of small squares
            grid = VGroup()
            for x in range(4):
                for y in range(4):
                    sq = Square(side_length=0.15, color=WHITE, stroke_width=1)
                    sq.move_to(np.array([x*0.15, y*0.15, 0]))
                    grid.add(sq)
            grid.center()
            # Position matrix to the right of the start vectors
            grid.move_to(LEFT * 1 + UP * (1.5 - i))
            matrices.add(grid)
        # Animation: Split vector into 4 and show matrices
        self.play(
            ReplacementTransform(complex_vector, vectors),
            FadeIn(matrices),
            run_time=1.5
        )
        # Animate vectors moving "through" matrices
        # We move them to the right of the matrices
        processed_vectors = vectors.copy()
        for i, vec in enumerate(processed_vectors):
            vec.move_to(RIGHT * 1.5 + UP * (1.5 - i))
        self.play(
            Transform(vectors, processed_vectors),
            # Flash the matrices to indicate computation
            matrices.animate.set_color(BLUE),
            run_time=1.5
        )
        self.wait(0.5)
        # ---------------------------------------------------------
        # PHASE 3: PROJECTION ONTO SUBSPACES (9s - 13.5s)
        # ---------------------------------------------------------
        # Create 4 Planes (Rectangles) representing subspaces
        planes = VGroup()
        patterns = VGroup() # Dots on planes
        # Define positions for the planes in a semi-circle or spread out
        plane_positions = [
            UP * 2 + RIGHT * 4,
            UP * 0.5 + RIGHT * 5,
            DOWN * 0.5 + RIGHT * 5,
            DOWN * 2 + RIGHT * 4
        ]
        rotations = [
            [0, 0, 0],           # Facing forward
            [0, -45*DEGREES, 0], # Angled
            [0, 45*DEGREES, 0],  # Angled
            [90*DEGREES, 0, 0]   # Flat
        ]
        for i, (pos, rot, col) in enumerate(zip(plane_positions, rotations, colors)):
            # The Plane
            plane = Rectangle(height=1.5, width=1.5, color=col, fill_opacity=0.3)
            plane.move_to(pos)
            plane.rotate(rot[0], axis=RIGHT)
            plane.rotate(rot[1], axis=UP)
            # The "Cluster Patterns" (Dots)
            dots = VGroup()
            # Create random-looking clusters specific to each head
            if i == 0: # Syntax (Linear)
                dots.add(Circle(radius=0.05, color=WHITE, fill_opacity=1).move_to(plane.get_center() + plane.get_right()*0.4))
                dots.add(Circle(radius=0.05, color=WHITE, fill_opacity=1).move_to(plane.get_center() + plane.get_left()*0.4))
            elif i == 1: # Semantic (Grouped)
                dots.add(Circle(radius=0.05, color=WHITE, fill_opacity=1).move_to(plane.get_center() + UP*0.3))
                dots.add(Circle(radius=0.05, color=WHITE, fill_opacity=1).move_to(plane.get_center() + UP*0.4 + RIGHT*0.1))
            elif i == 2: # Context (Spread)
                dots.add(Circle(radius=0.05, color=WHITE, fill_opacity=1).move_to(plane.get_center() + UL*0.4))
                dots.add(Circle(radius=0.05, color=WHITE, fill_opacity=1).move_to(plane.get_center() + DR*0.4))
            else: # Positional (Grid)
                dots.add(Circle(radius=0.05, color=WHITE, fill_opacity=1).move_to(plane.get_center()))
            # Group plane and dots
            subspace = VGroup(plane, dots)
            planes.add(subspace)
        # Animation: Vectors hit the "screen" area and become planes
        self.play(
            FadeOut(vectors),
            FadeOut(matrices),
            ReplacementTransform(processed_vectors, planes),
            run_time=2.0
        )
        # Camera Move to inspect planes
        self.move_camera(phi=60 * DEGREES, theta=-10 * DEGREES, run_time=2.0)
        # ---------------------------------------------------------
        # PHASE 4: CONCATENATION (13.5s - 17.272s)
        # ---------------------------------------------------------
        # Create the final tensor block
        # We stack the planes into a cube-like structure
        target_stack = VGroup()
        for i, plane_group in enumerate(planes):
            # Extract just the rectangle for the stack visual (ignore dots for cleanliness or keep them)
            rect = plane_group[0].copy()
            rect.set_fill(opacity=0.8)
            rect.rotate(-rotations[i][0], axis=RIGHT) # Reset rotation
            rect.rotate(-rotations[i][1], axis=UP)
            # Stack them along depth (Z) or Height (Y). Let's do a vertical stack for clarity.
            rect.move_to(ORIGIN + UP * (i * 0.3) - UP * 0.5)
            rect.scale(0.8) # Make it compact
            target_stack.add(rect)
        target_stack.rotate(70 * DEGREES, axis=RIGHT)
        target_stack.rotate(-30 * DEGREES, axis=UP)
        final_text = Text("Concatenated Subspaces", font_size=30).to_corner(DC)
        # Animation: Planes slide together
        self.play(
            Transform(planes, target_stack),
            FadeIn(final_text),
            run_time=3.0
        )
        self.wait(0.772)
        
        # Dynamic Duration Hold
        # We wait for the specific audio duration passed by the engine
        self.wait(17.272)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
