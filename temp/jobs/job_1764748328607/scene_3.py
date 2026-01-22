
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("SLO 3: High-Level Architecture", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Create the Encoder and Decoder Stacks
        encoder_x = -3.5
        decoder_x = 3.5
        layer_height = 0.8
        layer_width = 2.5
        num_layers = 6
        # Helper function to create a stack of blocks
        def create_stack(x_pos, color, label_text):
            stack = VGroup()
            for i in range(num_layers):
                # Translucent blocks
                block = Rectangle(
                    width=layer_width, 
                    height=layer_height, 
                    stroke_color=color, 
                    stroke_width=2,
                    fill_color=color, 
                    fill_opacity=0.2
                )
                stack.add(block)
            stack.arrange(UP, buff=0.1)
            stack.move_to([x_pos, 0, 0])
            label = Text(label_text, font_size=24, color=color)
            label.next_to(stack, DOWN, buff=0.5)
            return stack, label
        # Helper to create the data matrix (visual representation of 10x64)
        def create_data_matrix(rows=4, cols=10, color=BLUE):
            matrix = VGroup()
            for r in range(rows):
                for c in range(cols):
                    dot = Square(side_length=0.15)
                    dot.set_stroke(width=0)
                    dot.set_fill(color, opacity=0.8)
                    matrix.add(dot)
            matrix.arrange_in_grid(rows, cols, buff=0.05)
            return matrix
        # 1. Setup Scene
        encoder_stack, enc_label = create_stack(encoder_x, BLUE, "Encoder")
        decoder_stack, dec_label = create_stack(decoder_x, YELLOW, "Decoder")
        # Group for entry animation
        scene_layout = VGroup(encoder_stack, enc_label, decoder_stack, dec_label)
        # 2. Animation: Intro (2 seconds)
        self.play(
            FadeIn(scene_layout, shift=UP),
            run_time=2
        )
        # 3. Encoder Processing (5 seconds)
        # Create input matrix at bottom of encoder
        input_matrix = create_data_matrix(color=BLUE_E)
        input_matrix.next_to(encoder_stack, DOWN, buff=1.5) # Start lower
        # Hide it initially behind a mask or just fade in
        self.add(input_matrix)
        # Animate moving up through the stack
        # We simulate parallel processing by changing color as it moves up
        target_pos = encoder_stack.get_top() + UP * 0.5
        self.play(
            input_matrix.animate.move_to(encoder_stack.get_center()).set_color(TEAL),
            run_time=2.5,
            rate_func=linear
        )
        self.play(
            input_matrix.animate.move_to(target_pos).set_color(GREEN),
            run_time=2.5,
            rate_func=linear
        )
        # 4. Cross Attention Mechanism (3 seconds)
        # Project state from Top of Encoder to ALL layers of Decoder
        connections = VGroup()
        start_point = input_matrix.get_right()
        for layer in decoder_stack:
            # Create a line/arrow from encoder top to each decoder layer
            arrow = Arrow(
                start=start_point, 
                end=layer.get_left(), 
                buff=0.1, 
                color=GREEN, 
                stroke_width=3,
                max_tip_length_to_length_ratio=0.15
            )
            connections.add(arrow)
        self.play(
            LaggedStartMap(GrowArrow, connections, lag_ratio=0.1),
            run_time=2
        )
        # Flash the decoder layers to show they received info
        self.play(
            decoder_stack.animate.set_fill(opacity=0.5),
            rate_func=there_and_back,
            run_time=1
        )
        # 5. Decoder Processing (5 seconds)
        # Decoder input starts at bottom
        dec_input = create_data_matrix(color=YELLOW_E)
        dec_input.next_to(decoder_stack, DOWN, buff=1.5)
        self.add(dec_input)
        # Move up decoder, integrating the lateral info (visualized by color mix)
        # It moves through the connections we just drew
        dec_target_pos = decoder_stack.get_top() + UP * 0.5
        self.play(
            dec_input.animate.move_to(decoder_stack.get_center()).set_color(ORANGE),
            run_time=2.5,
            rate_func=linear
        )
        # Fade out connections as they are "consumed"
        self.play(
            dec_input.animate.move_to(dec_target_pos).set_color(RED),
            FadeOut(connections, run_time=1.5),
            run_time=2.5,
            rate_func=linear
        )
        # 6. Output Probability Vector (3 seconds)
        # Transform the matrix into a single probability vector (flat bar)
        output_vector = Rectangle(width=2.5, height=0.3, fill_color=PURPLE, fill_opacity=1, stroke_width=1)
        output_vector.move_to(dec_target_pos)
        output_label = Text("Probabilities", font_size=20).next_to(output_vector, UP)
        self.play(
            ReplacementTransform(dec_input, output_vector),
            FadeOut(input_matrix), # Cleanup encoder top
            run_time=1.5
        )
        self.play(
            Write(output_label),
            output_vector.animate.set_style(stroke_color=WHITE, stroke_width=3),
            run_time=1.5
        )
        # Final slight pause to fill time budget
        self.wait(0.184)
        
        # Dynamic Duration Hold
        # We wait for the specific audio duration passed by the engine
        self.wait(18.184)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
