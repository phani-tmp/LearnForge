
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        
        
        # Main Content
        # Setup the initial Value vectors (V) representing information in tokens
        v_colors = [RED, TEAL, BLUE]
        weights_val = [0.2, 0.7, 0.1]  # The attention weights summing to 1.0
        # Create initial vectors displayed side-by-side
        vectors = VGroup(*[
            Arrow(start=ORIGIN, end=UP * 2, buff=0, color=c, stroke_width=6) 
            for c in v_colors
        ]).arrange(RIGHT, buff=1.5).shift(DOWN * 0.5)
        # Labels for vectors
        v_labels = VGroup(*[
            MathTex(f"V_{i+1}").next_to(v, DOWN) 
            for i, v in enumerate(vectors)
        ])
        # Display initial state
        self.play(
            LaggedStart(*[GrowArrow(v) for v in vectors], lag_ratio=0.2),
            Write(v_labels),
            run_time=1.5
        )
        # 1. Show Attention Weights
        weight_labels = VGroup()
        scaled_vectors = VGroup()
        for i, (vec, w) in enumerate(zip(vectors, weights_val)):
            # Label showing the weight
            lbl = MathTex(f"\\times {w}").next_to(vec, UP)
            weight_labels.add(lbl)
            # Create the scaled vector (visualizing weight application)
            # We create a new arrow that is shorter based on the weight
            scaled_vec = Arrow(
                start=vec.get_start(), 
                end=vec.get_start() + (vec.get_end() - vec.get_start()) * w, 
                buff=0, 
                color=vec.get_color(),
                stroke_width=6
            )
            scaled_vectors.add(scaled_vec)
        self.play(Write(weight_labels), run_time=1)
        # 2. Apply Weights (Scale the vectors)
        self.play(
            Transform(vectors, scaled_vectors),
            FadeOut(weight_labels),
            run_time=1.5
        )
        # 3. Aggregate (Vector Addition / Weighted Sum)
        # We move them tip-to-tail to visualize summation
        sum_text = Text("Weighted Sum", font_size=24).to_corner(UL)
        origin_point = DOWN * 1.5 # Central point for the sum
        # Calculate positions for tip-to-tail arrangement
        target_vectors = VGroup()
        current_start = origin_point
        for vec in vectors:
            vec_vector = vec.get_end() - vec.get_start() # Get the vector direction/magnitude
            new_arrow = Arrow(
                start=current_start, 
                end=current_start + vec_vector, 
                buff=0, 
                color=vec.get_color(),
                stroke_width=6
            )
            target_vectors.add(new_arrow)
            current_start = current_start + vec_vector
        self.play(
            Write(sum_text),
            Transform(vectors, target_vectors),
            FadeOut(v_labels),
            run_time=2
        )
        # 4. Final Result: The Context-Aware Embedding
        final_end = current_start
        result_vector = Arrow(
            start=origin_point, 
            end=final_end, 
            buff=0, 
            color=YELLOW, 
            stroke_width=8
        )
        result_label = Text("Context Vector", font_size=32, color=YELLOW).next_to(result_vector, RIGHT)
        self.play(
            ReplacementTransform(vectors, result_vector),
            run_time=1
        )
        self.play(Write(result_label), run_time=1)
        self.wait(1)
        
        
