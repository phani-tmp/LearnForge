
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
        header = Text("SLO 4: Input Representation: E", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Setup
        # 1. INITIAL TEXT & EMBEDDING GENERATION (0s - 3s)
        # Define the input sentence
        sentence = ["DATA", "FLOWS", "LIKE", "WATER"]
        text_objs = VGroup(*[Text(w, font="Arial", weight="BOLD").scale(0.6) for w in sentence])
        text_objs.arrange(RIGHT, buff=0.8)
        text_objs.move_to(UP * 2.5)
        self.play(Write(text_objs), run_time=1.5)
        # Create the Embedding Matrix (4 columns, 6 dimensions/rows)
        # Visual style: Heatmap columns
        dim_rows = 6
        seq_len = 4
        box_size = 0.6
        embedding_grp = VGroup()
        for i in range(seq_len):
            col = VGroup()
            for j in range(dim_rows):
                # Random opacity to simulate data values
                opacity = 0.3 + (random.random() * 0.7)
                sq = Square(side_length=box_size)
                sq.set_fill(BLUE, opacity=opacity)
                sq.set_stroke(BLUE_E, 1)
                col.add(sq)
            col.arrange(DOWN, buff=0)
            embedding_grp.add(col)
        embedding_grp.arrange(RIGHT, buff=0.2)
        embedding_grp.move_to(ORIGIN)
        # Transform words into their vector columns
        self.play(
            ReplacementTransform(text_objs, embedding_grp),
            run_time=1.5
        )
        # 2. THE SHUFFLE - BLINDNESS TO ORDER (3s - 6s)
        # Label for the problem
        problem_text = Text("NO ORDER INFO", font="Arial", color=RED).scale(0.5)
        problem_text.next_to(embedding_grp, UP)
        self.play(FadeIn(problem_text), run_time=0.5)
        # Shuffle animation: Swap column 1 and 2 (indices)
        col_1 = embedding_grp[1]
        col_2 = embedding_grp[2]
        c1_pos = col_1.get_center()
        c2_pos = col_2.get_center()
        self.play(
            col_1.animate.move_to(c2_pos),
            col_2.animate.move_to(c1_pos),
            run_time=1.0,
            rate_func=there_and_back
        )
        self.play(FadeOut(problem_text), run_time=0.5)
        # 3. POSITIONAL ENCODING OVERLAY (6s - 11s)
        # Create PE Matrix (Same shape, different pattern)
        pe_grp = VGroup()
        wave_curves = VGroup() # Visual aid for the waves
        for i in range(seq_len):
            col = VGroup()
            # Create a sine wave visual for this position
            freq = 1.0 + (i * 0.5)
            # Draw the wave curve overlaid
            axes_temp = Axes(
                x_range=[0, dim_rows, 1], y_range=[-1, 1],
                x_length=box_size, y_length=dim_rows*box_size,
                axis_config={"include_ticks": False, "stroke_opacity": 0}
            )
            curve = axes_temp.plot(lambda t: math.sin(t * freq), color=YELLOW)
            curve.rotate(-90 * DEGREES)
            curve.move_to(embedding_grp[i].get_center())
            wave_curves.add(curve)
            for j in range(dim_rows):
                # Calculate opacity based on sine wave
                val = (math.sin(j * freq) + 1) / 2 # Normalize 0 to
        
        # Dynamic Duration Hold
        # We wait for the specific audio duration passed by the engine
        self.wait(17.44)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
