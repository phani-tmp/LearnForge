
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("SLO 11: Residual Connections a", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Helper function to create vector visuals (Inner logic compatible)
        def create_vector_visual(values, color=BLUE, loc=ORIGIN, label_text=""):
            group = VGroup()
            box_group = VGroup()
            text_group = VGroup()
            for i, val in enumerate(values):
                # Square container
                sq = Square(side_length=0.7)
                sq.set_stroke(color, width=2)
                sq.set_fill(color, opacity=0.2)
                # Position vertically
                sq.move_to(loc + DOWN * i * 0.7)
                # Value text (No LaTeX)
                val_str = f"{val:.1f}"
                txt = Text(val_str, font_size=20, color=WHITE)
                txt.move_to(sq.get_center())
                box_group.add(sq)
                text_group.add(txt)
            group.add(box_group, text_group)
            # Optional Label above
            if label_text:
                lbl = Text(label_text, font_size=24, color=color)
                lbl.next_to(box_group, UP, buff=0.2)
                group.add(lbl)
            return group
        # --- SCENE SETUP ---
        # 1. Define Data
        input_vals = [2.0, -1.0, 0.5, 3.5]
        noise_vals = [0.2, 0.3, -0.2, 0.1] # Represents the "F(x)" transformation
        sum_vals = [i + n for i, n in zip(input_vals, noise_vals)]
        norm_vals = [-0.5, -1.0, 0.0, 1.0] # Simplified normalized values for visual clarity
        # 2. Create Objects
        # Locations
        start_pos = LEFT * 5 + UP * 1
        block_pos = LEFT * 2 + UP * 0
        add_pos = RIGHT * 1 + UP * 1
        final_pos = RIGHT * 4 + UP * 1
        # Input Vector
        input_vec = create_vector_visual(input_vals, BLUE, start_pos, "Input x")
        # Transformation Block
        block = Rectangle(height=2.5, width=2.0, color=TEAL)
        block.set_fill(TEAL, opacity=0.3)
        block.move_to(block_pos + DOWN * 0.5) # Align somewhat with vector center
        block_label = Text("Layer\nF(x)", font_size=24, color=TEAL_A).move_to(block.get_center())
        block_group = VGroup(block, block_label)
        # Operations
        plus_sign = Text("+", font_size=40).move_to(add_pos + DOWN*1)
        # Paths
        # Path A: Straight through block
        path_a_line = Line(start_pos + RIGHT*0.5 + DOWN*1, block.get_left())
        path_a_out = Line(block.get_right(), add_pos + LEFT*0.5 + DOWN*1)
        # Path B: Skip Connection (Curved Arc)
        # Control points for a nice arc over the block
        path_b_arc = ArcBetweenPoints(
            start_pos + RIGHT*0.5 + UP*0.5, 
            add_pos + LEFT*0.5 + UP*0.5, 
            angle=-PI/2
        )
        path_b_arc.set_color(BLUE_B)
        path_b_arc.set_stroke(width=4)
        # Vectors for intermediate steps
        processed_vec = create_vector_visual(noise_vals, TEAL, add_pos + DOWN*1, "F(x)")
        processed_vec.scale(0.8).move_to(add_pos + DOWN*1) # Smaller to represent delta
        residual_vec_copy = create_vector_visual(input_vals, BLUE, add_pos + DOWN*1, "")
        residual_vec_copy.set_opacity(0) # Hidden initially
        sum_vec = create_vector_visual(sum_vals, GREEN, final_pos, "x + F(x)")
        # Layer Norm Objects
        # Vertical Number Line next to output
        axis = NumberLine(
            x_range=[-4, 4, 1],
            length=4,
            rotation=90 * DEGREES,
            include_numbers=False # Cleaner look
        )
        axis.next_to(sum_vec, RIGHT, buff=1)
        axis_ticks = VGroup()
        for i in range(-4, 5):
            tick = Line(LEFT*0.1, RIGHT*0.1).move_to(axis.n2p(i))
            axis_ticks.add(tick)
        axis_group = VGroup(axis, axis_ticks)
        axis_label = Text("Norm", font_size=18).next_to(axis, UP)
        # Dots for values
        dots = VGroup()
        for val in sum_vals:
            d = Dot(color=GREEN).move_to(axis.n2p(val))
            dots.add(d)
        # Normalized Vector (Final state)
        final_norm_vec = create_vector_visual(norm_vals, YELLOW, final_pos, "LN(x + F(x))")
        # --- ANIMATION SEQUENCE ---
        # Setup (2s)
        self.play(FadeIn(input_vec), FadeIn(block_group), run_time=1.5)
        self.wait(0.5)
        # 1. Forward Pass & Split (4s)
        # Show flow splitting
        self.play(
            Create(path_a_line),
            Create(path_b_arc),
            run_time=1.5
        )
        # Animate "packets" of data
        packet_main = Square(side_length=0.2, color=BLUE, fill_opacity=1).move_to(path_a_line.get_start())
        packet_skip = Square(side_length=0.2, color=BLUE, fill_opacity=1).move_to(path_b_arc.get_start())
        self.play(
            MoveAlongPath(packet_main, path_a_line),
            MoveAlongPath(packet_skip, path_b_arc),
            run_time=1.5,
            rate_func=linear
        )
        # Main path enters block, transforms, exits
        self.play(
            FadeOut(packet_main),
            Flash(block, color=TEAL, run_time=0.5),
            Create(path_a_out)
        )
        # 2. Addition (3s)
        # Show the two components arriving at addition point
        self.play(
            FadeIn(processed_vec), # The F(x) output
            FadeOut(packet_skip),
            FadeIn(residual_vec_copy), # The x arriving from skip
            FadeIn(plus_sign),
            run_time=1.0
        )
        # Merge them
        self.play(
            ReplacementTransform(processed_vec, sum_vec),
            ReplacementTransform(residual_vec_copy, sum_vec),
            FadeOut(plus_sign),
            run_time=1.5
        )
        self.wait(0.5)
        # 3. Layer Normalization (4.5s)
        # Intro Axis and map points
        self.play(
            Create(axis_group),
            Create(axis_label),
            TransformFromCopy(sum_vec[0], dots), # Visualize values moving to line
            run_time=1.5
        )
        # Animate Normalization: Shift to center (0), Scale to unit variance
        # Calculate target positions (visually approximated to standard normal)
        target_dots = VGroup()
        for val in norm_vals:
            d = Dot(color=YELLOW).move_to(axis.n2p(val))
            target_dots.add(d)
        self.play(
            Transform(dots, target_dots),
            Transform(sum_vec, final_norm_vec), # Update numbers in vector box
            run_time=2.5,
            rate_func=smooth
        )
        self.wait(0.5)
        # 4. Backward Pass / Gradient Flow (3.5s)
        # Highlight the return path
        back_arrow = Arrow(
            start=final_pos + LEFT, 
            end=start_pos + RIGHT, 
            path_arc=PI/2, 
            color=YELLOW, 
            buff=0,
            max_tip_length_to_length_ratio=0.1
        )
        # Match the arc curve roughly
        highway_glow = path_b_arc.copy().set_color(YELLOW).set_stroke(width=8, opacity=0.5)
        # Text explaining stability
        gradient_txt = Text("Gradients Flow Unimpeded", font_size=24, color=YELLOW)
        gradient_txt.next_to(path_b_arc, UP)
        self.play(
            Create(highway_glow),
            ShowPassingFlash(path_b_arc.copy().set_color(YELLOW).set_stroke(width=6), time_width=0.5, run_time=1.5),
            Write(gradient_txt),
            run_time=2.0
        )
        self.play(
            Indicate(highway_glow, scale_factor=1.1),
            run_time=1.5
        )
        
        # Dynamic Duration Hold
        # We wait for the specific audio duration passed by the engine
        self.wait(17.272)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
