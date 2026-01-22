
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("SLO 9: Multi-Head Attention: P", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Setup the camera and background
        self.camera.background_color = "#111111"
        # 1. CREATE OBJECTS
        # --- Input Vector ---
        # Representing a 3-dimensional input embedding
        input_origin = LEFT * 5
        input_vec = Arrow(start=input_origin + DOWN, end=input_origin + UP, color=WHITE, buff=0)
        input_label = Text("Input Vector (3D)", font_size=20, color=WHITE).next_to(input_vec, DOWN)
        # --- Matrices (Weights) ---
        # 3 distinct weight matrices (3x2 dimensions visually)
        def create_grid(color, center_point):
            grid = VGroup()
            # 3 rows, 2 columns grid
            for i in range(3): # rows
                for j in range(2): # cols
                    sq = Square(side_length=0.4)
                    sq.set_stroke(color, width=2)
                    sq.set_fill(color, opacity=0.2)
                    sq.move_to(center_point + np.array([(j-0.5)*0.4, (1-i)*0.4, 0]))
                    grid.add(sq)
            return grid
        # Positions for the 3 heads (Top, Middle, Bottom)
        pos_top = UP * 2.5
        pos_mid = ORIGIN
        pos_bot = DOWN * 2.5
        matrix_red = create_grid(RED, LEFT * 1 + pos_top)
        matrix_green = create_grid(GREEN, LEFT * 1 + pos_mid)
        matrix_blue = create_grid(BLUE, LEFT * 1 + pos_bot)
        label_w1 = Text("W1", font_size=16, color=RED).next_to(matrix_red, UP)
        label_w2 = Text("W2", font_size=16, color=GREEN).next_to(matrix_green, UP)
        label_w3 = Text("W3", font_size=16, color=BLUE).next_to(matrix_blue, UP)
        # --- Projection Planes (Subspaces) ---
        # 2D planes oriented differently
        def create_subspace(color, position, angle):
            # The plane
            plane = Rectangle(width=2.5, height=2.0, color=color)
            plane.set_fill(color, opacity=0.15)
            plane.move_to(position)
            # Local Axes to emphasize 2D nature
            local_axes = Axes(
                x_range=[-1, 1], y_range=[-1, 1], 
                x_length=2, y_length=1.5,
                axis_config={"color": color, "stroke_width": 1}
            ).move_to(position)
            group = VGroup(plane, local_axes)
            group.rotate(angle)
            return group
        plane_red = create_subspace(RED, RIGHT * 2.5 + pos_top, 15 * DEGREES)
        plane_green = create_subspace(GREEN, RIGHT * 2.5 + pos_mid, -10 * DEGREES)
        plane_blue = create_subspace(BLUE, RIGHT * 2.5 + pos_bot, 5 * DEGREES)
        # --- Projected Vectors ---
        # The result of Input x Matrix = Vector on Plane
        # They should look "flat" on the planes
        vec_red = Arrow(start=LEFT*0.5, end=RIGHT*0.5, color=RED, buff=0).move_to(plane_red).rotate(15*DEGREES)
        vec_green = Arrow(start=DOWN*0.5, end=UP*0.5, color=GREEN, buff=0).move_to(plane_green).rotate(-10*DEGREES)
        vec_blue = Arrow(start=LEFT*0.5+DOWN*0.5, end=RIGHT*0.5+UP*0.5, color=BLUE, buff=0).move_to(plane_blue).rotate(5*DEGREES)
        # --- Concatenation Stack ---
        stack_x = RIGHT * 6
        stack_box = Rectangle(width=1, height=4, color=YELLOW).move_to(stack_x)
        stack_label = Text("Concatenated Output", font_size=18, color=YELLOW).next_to(stack_box, UP)
        # Final segments inside the stack
        seg_red = Rectangle(width=0.8, height=1, color=RED, fill_opacity=0.5).move_to(stack_x + UP * 1.2)
        seg_green = Rectangle(width=0.8, height=1, color=GREEN, fill_opacity=0.5).move_to(stack_x)
        seg_blue = Rectangle(width=0.8, height=1, color=BLUE, fill_opacity=0.5).move_to(stack_x + DOWN * 1.2)
        # 2. ANIMATION SEQUENCE
        # Initial State
        self.play(FadeIn(input_vec), Write(input_label), run_time=1.5)
        self.wait(0.5)
        # Split Input
        input_ghost_1 = input_vec.copy().set_opacity(0.4)
        input_ghost_2 = input_vec.copy().set_opacity(0.4)
        input_ghost_3 = input_vec.copy().set_opacity(0.4)
        self.play(
            input_ghost_1.animate.move_to(LEFT * 3.5 + pos_top),
            input_ghost_2.animate.move_to(LEFT * 3.5 + pos_mid),
            input_ghost_3.animate.move_to(LEFT * 3.5 + pos_bot),
            run_time=2.5
        )
        # Show Matrices
        self.play(
            FadeIn(matrix_red), Write(label_w1),
            FadeIn(matrix_green), Write(label_w2),
            FadeIn(matrix_blue), Write(label_w3),
            run_time=2.0
        )
        # Show Planes (Subspaces)
        self.play(
            Create(plane_red),
            Create(plane_green),
            Create(plane_blue),
            run_time=2.0
        )
        # Project: Vectors move through matrices to planes
        self.play(
            ReplacementTransform(input_ghost_1, vec_red),
            ReplacementTransform(input_ghost_2, vec_green),
            ReplacementTransform(input_ghost_3, vec_blue),
            # Flash matrices to indicate computation
            matrix_red.animate.set_fill(opacity=0.6),
            matrix_green.animate.set_fill(opacity=0.6),
            matrix_blue.animate.set_fill(opacity=0.6),
            run_time=3.0
        )
        # Restore matrix opacity
        self.play(
            matrix_red.animate.set_fill(opacity=0.2),
            matrix_green.animate.set_fill(opacity=0.2),
            matrix_blue.animate.set_fill(opacity=0.2),
            run_time=0.5
        )
        self.wait(1.0)
        # Concatenation: Move vectors to stack
        # We transform the arrows into the rectangle segments
        self.play(
            self.camera.frame.animate.shift(RIGHT * 1.5).scale(1.1), # Slight camera pan/zoom to fit output
            ReplacementTransform(vec_red, seg_red),
            ReplacementTransform(vec_green, seg_green),
            ReplacementTransform(vec_blue, seg_blue),
            Create(stack_box),
            Write(stack_label),
            run_time=3.5
        )
        # Final connection lines to show flow
        line_top = Line(plane_red.get_right(), seg_red.get_left(), color=RED, stroke_opacity=0.5)
        line_mid = Line(plane_green.get_right(), seg_green.get_left(), color=GREEN, stroke_opacity=0.5)
        line_bot = Line(plane_blue.get_right(), seg_blue.get_left(), color=BLUE, stroke_opacity=0.5)
        self.play(
            Create(line_top),
            Create(line_mid),
            Create(line_bot),
            run_time=2.0
        )
        # Final pause to fill time
        self.wait(7.0)
        
        # Dynamic Duration Hold
        # We wait for the specific audio duration passed by the engine
        self.wait(25.504)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
