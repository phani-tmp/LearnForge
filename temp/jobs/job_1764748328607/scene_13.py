
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("SLO 13: Encoder-Decoder Attent", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Setup: Define positions and data
        # Encoder Keys: 5 vectors, Decoder Query: 1 vector
        encoder_positions = [LEFT * 3 + RIGHT * 1.5 * i for i in range(5)]
        decoder_pos = UP * 2.5
        # 1. Create Encoder Matrix (Keys)
        # Visualizing as vertical columns (Rectangles)
        keys = VGroup()
        for pos in encoder_positions:
            # A vector representation: A rectangle with subdivisions
            vec = VGroup(
                Rectangle(height=2, width=0.8, color=BLUE, fill_opacity=0.3),
                Line(start=pos + UP*0.5 + LEFT*0.4, end=pos + UP*0.5 + RIGHT*0.4, color=BLUE),
                Line(start=pos + LEFT*0.4, end=pos + RIGHT*0.4, color=BLUE),
                Line(start=pos + DOWN*0.5 + LEFT*0.4, end=pos + DOWN*0.5 + RIGHT*0.4, color=BLUE)
            )
            vec.move_to(pos + DOWN) # Shift down
            keys.add(vec)
        keys_label = Text("Encoder Outputs (Keys)", font_size=24, color=BLUE).next_to(keys, DOWN)
        # 2. Create Decoder State (Query)
        query_vec = VGroup(
            Rectangle(height=2, width=0.8, color=TEAL, fill_opacity=0.5),
            Line(start=UP*0.5 + LEFT*0.4, end=UP*0.5 + RIGHT*0.4, color=TEAL),
            Line(start=LEFT*0.4, end=RIGHT*0.4, color=TEAL),
            Line(start=DOWN*0.5 + LEFT*0.4, end=DOWN*0.5 + RIGHT*0.4, color=TEAL)
        ).move_to(decoder_pos)
        query_label = Text("Decoder State (Query)", font_size=24, color=TEAL).next_to(query_vec, UP)
        # ANIMATION PHASE 1: Setup (3s)
        self.play(FadeIn(keys), Write(keys_label), run_time=1.5)
        self.play(FadeIn(query_vec), Write(query_label), run_time=1.5)
        # ANIMATION PHASE 2: The Query / Dot Products (4s)
        # Draw lines from Query to each Key
        query_lines = VGroup()
        for key in keys:
            # Create a line from bottom of query to top of key
            line = Line(query_vec.get_bottom(), key.get_top(), color=YELLOW, stroke_opacity=0.5)
            query_lines.add(line)
        self.play(ShowCreation(query_lines), run_time=2)
        # Simulate Dot Product Calculation (Flash/Pulse)
        # Define relevance weights (The 3rd item is the "match")
        weights = [0.1, 0.2, 0.9, 0.2, 0.1]
        score_bars = VGroup()
        for i, (key, weight) in enumerate(zip(keys, weights)):
            # Create a bar representing the score
            bar_height = weight * 2
            bar = Rectangle(height=bar_height, width=0.8, color=YELLOW, fill_opacity=0.8)
            bar.move_to(key.get_top() + UP * (bar_height / 2 + 0.1))
            score_bars.add(bar)
        self.play(
            FadeIn(score_bars, shift=UP * 0.5),
            query_lines.animate.set_color(YELLOW).set_stroke(width=1, opacity=0.2),
            run_time=2
        )
        # ANIMATION PHASE 3: The Spotlight / Probability Distribution (4s)
        # Connect the tops of the score bars to form a curve
        curve_points = [bar.get_top() for bar in score_bars]
        # Add start and end points near zero for the curve look
        curve_points = [score_bars[0].get_bottom() + LEFT] + curve_points + [score_bars[-1].get_bottom() + RIGHT]
        # Create the visual curve using Lines
        spotlight_curve = VGroup()
        for i in range(len(curve_points) - 1):
            spotlight_curve.add(Line(curve_points[i], curve_points[i+1], color=YELLOW, stroke_width=4))
        label_attn = Text("Attention Scores", font_size=24, color=YELLOW).next_to(spotlight_curve, UP)
        self.play(
            ReplacementTransform(score_bars, spotlight_curve),
            FadeOut(query_lines),
            Write(label_attn),
            run_time=2
        )
        # Highlight the "Matched" vector (Index 2)
        self.play(
            spotlight_curve.animate.set_stroke(width=6, opacity=1).set_color(YELLOW),
            keys[2].animate.set_color(YELLOW).set_opacity(1),
            run_time=2
        )
        # ANIMATION PHASE 4: Weighting & Context (4.7s)
        # Scale vectors based on weights
        # High weight -> Big/Bright, Low weight -> Small/Dim
        transforms = []
        for i, (key, weight) in enumerate(zip(keys, weights)):
            if i == 2:
                # The relevant info
                transforms.append(key.animate.scale(1.2).set_fill(opacity=1))
            else:
                # Noise/Irrelevant info
                transforms.append(key.animate.scale(0.5).set_opacity(0.2))
        self.play(*transforms, FadeOut(spotlight_curve), FadeOut(label_attn), run_time=2)
        # Merge into Context Vector
        # Move all keys to the center
        context_vector = Rectangle(height=2.4, width=0.8, color=GREEN, fill_opacity=1)
        context_vector.move_to(encoder_positions[2] + DOWN) # Center position
        context_label = Text("Context Vector", font_size=24, color=GREEN).next_to(context_vector, DOWN)
        self.play(
            ReplacementTransform(keys, context_vector),
            FadeOut(keys_label),
            FadeOut(query_vec), 
            FadeOut(query_label),
            Write(context_label),
            run_time=2.7
        )
        
        # Dynamic Duration Hold
        # We wait for the specific audio duration passed by the engine
        self.wait(15.712)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
