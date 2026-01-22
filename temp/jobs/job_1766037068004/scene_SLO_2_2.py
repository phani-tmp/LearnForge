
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
        # Scene 2: The De-coupled Rotary Positional Embeddings (RoPE) and Efficient Inference Caching - Part 2
        # Focus: Multi-head Latent Attention (MLA) and Low-Rank Compression
        # 1. Setup Title and Context
        title = Text("Multi-head Latent Attention (MLA)", font_size=40, color=BLUE)
        title.to_edge(UP)
        self.play(Write(title), run_time=1.5)
        # 2. Create Representations of Large Key and Value Matrices (The Problem)
        # We create two large grids to represent the memory-heavy K and V matrices
        def create_grid(rows, cols, color, label_text):
            squares = VGroup()
            for i in range(rows):
                for j in range(cols):
                    sq = Square(side_length=0.4, color=color, fill_opacity=0.3)
                    sq.move_to(np.array([j * 0.5, -i * 0.5, 0]))
                    squares.add(sq)
            squares.center()
            label = Text(label_text, font_size=24, color=color)
            label.next_to(squares, UP)
            return VGroup(squares, label)
        k_matrix = create_grid(6, 4, TEAL, "Keys (K)")
        v_matrix = create_grid(6, 4, GREEN, "Values (V)")
        # Position them
        k_matrix.move_to(LEFT * 3)
        v_matrix.move_to(RIGHT * 3)
        self.play(
            FadeIn(k_matrix, shift=UP),
            FadeIn(v_matrix, shift=UP),
            run_time=2.0
        )
        self.wait(1.0)
        # 3. The "Low-Rank Joint Compression" (The Implosion)
        # Visualizing the squeezing of these matrices into a single latent vector
        compression_text = Text("Low-Rank Joint Compression", font_size=32, color=YELLOW)
        compression_text.next_to(title, DOWN)
        self.play(Write(compression_text), run_time=1.5)
        # Create the target compressed node (c_KV)
        # Using a glowing effect with concentric circles
        core_node = Circle(radius=0.3, color=WHITE, fill_color=YELLOW, fill_opacity=1)
        glow_1 = Circle(radius=0.5, color=YELLOW, fill_opacity=0.4, stroke_width=0)
        glow_2 = Circle(radius=0.8, color=YELLOW, fill_opacity=0.2, stroke_width=0)
        compressed_node = VGroup(glow_2, glow_1, core_node)
        compressed_node.move_to(ORIGIN + DOWN * 0.5)
        # Create the label c_KV manually without LaTeX
        c_char = Text("c", font_size=48, color=YELLOW)
        kv_sub = Text("KV", font_size=24, color=YELLOW)
        kv_sub.next_to(c_char, DR, buff=0.05).shift(UP * 0.1)
        c_kv_label = VGroup(c_char, kv_sub)
        c_kv_label.next_to(compressed_node, UP)
        # Animate the implosion
        # The matrices move to center and transform into the node
        self.play(
            ReplacementTransform(k_matrix, compressed_node),
            ReplacementTransform(v_matrix, compressed_node),
            FadeIn(c_kv_label, shift=DOWN),
            run_time=3.0
        )
        # Pulse the node to show density/energy
        self.play(
            core_node.animate.scale(1.2),
            glow_1.animate.scale(1.1),
            rate_func=there_and_back,
            run_time=1.0
        )
        # 4. Show the Down-Projection Architecture
        # Move the compressed node to the right to show the flow creating it
        architecture_group = VGroup(compressed_node, c_kv_label)
        self.play(
            architecture_group.animate.shift(RIGHT * 3),
            FadeOut(compression_text),
            run_time=1.5
        )
        # Create the Input Vector
        input_vec_squares = VGroup(*[
            Square(side_length=0.4, color=BLUE, fill_opacity=0.5).move_to(UP * (i*0.5)) 
            for i in range(4)
        ])
        input_vec_squares.center().move_to(LEFT * 4 + DOWN * 0.5)
        input_label = Text("Input", font_size=24, color=BLUE).next_to(input_vec_squares, UP)
        input_group = VGroup(input_vec_squares, input_label)
        # Create Down-Projection Layer (Trapezoid representing compression)
        # A polygon narrowing from left to right
        down_proj_shape = Polygon(
            [-1, 1.5, 0], [1, 0.5, 0], [1, -0.5, 0], [-1, -1.5, 0],
            color=GREY, fill_opacity=0.2, stroke_color=WHITE
        )
        down_proj_shape.move_to(ORIGIN + DOWN * 0.5)
        down_proj_label = Text("Down-Projection", font_size=20, color=GREY).next_to(down_proj_shape, UP)
        down_proj_layer = VGroup(down_proj_shape, down_proj_label)
        self.play(
            FadeIn(input_group, shift=RIGHT),
            Create(down_proj_layer),
            run_time=2.0
        )
        # Animate the flow: Input -> Projection -> Latent Node
        flow_line = Line(input_vec_squares.get_right(), down_proj_shape.get_left(), color=BLUE)
        flow_line_2 = Line(down_proj_shape.get_right(), compressed_node.get_left(), color=YELLOW)
        self.play(
            Create(flow_line),
            run_time=0.5
        )
        # Show "processing" in the layer
        processing_flash = down_proj_shape.copy().set_fill(BLUE, opacity=0.5)
        self.play(
            FadeIn(processing_flash),
            run_time=0.2
        )
        self.play(
            FadeOut(processing_flash),
            Create(flow_line_2),
            run_time=0.5
        )
        # Final glow of the latent vector
        self.play(
            Indicate(compressed_node, color=YELLOW, scale_factor=1.2),
            run_time=1.5
        )
        # Final pause to match narration duration
        self.wait(1.668)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 16.868
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
