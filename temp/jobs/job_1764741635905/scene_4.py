
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("SLO 4: Positional Encodings: I", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Setup: Word Embeddings (The "Bag of Words")
        # Represented as Squares to denote vector containers
        words = VGroup(*[
            Square(side_length=1.2, color=BLUE, fill_opacity=0.2)
            for _ in range(5)
        ]).arrange(RIGHT, buff=0.5).shift(DOWN * 1.5)
        # Labels for indices (0, 1, 2, 3, 4)
        word_indices = VGroup(*[
            Text(str(i), font_size=32, color=WHITE).move_to(w.get_center())
            for i, w in enumerate(words)
        ])
        # Setup: The Positional Encoding (The Sine Wave)
        # Using Axes to create a coordinate system for the wave
        axes = Axes(
            x_range=[0, 10], y_range=[-1.2, 1.2],
            x_length=8, y_length=2.5,
            axis_config={"include_tip": False, "include_numbers": False}
        ).to_edge(UP, buff=1)
        # Constructing the Sine Wave manually using Line segments
        # This represents the continuous positional function
        wave_points = [axes.c2p(x, np.sin(x)) for x in np.linspace(0, 10, 100)]
        wave = VGroup()
        for i in range(len(wave_points) - 1):
            wave.add(Line(wave_points[i], wave_points[i+1], color=YELLOW, stroke_width=4))
        # Setup: Sampling the Wave (Injecting Order)
        connections = VGroup()
        dots = VGroup()
        for i, w in enumerate(words):
            # Sample the wave at specific x-intervals corresponding to word positions
            x_val = i * 2 + 0.5
            y_val = np.sin(x_val)
            dot_pos = axes.c2p(x_val, y_val)
            # Dot on the wave
            d = Circle(radius=0.12, color=TEAL, fill_opacity=1).move_to(dot_pos)
            dots.add(d)
            # Arrow connecting position (wave) to token (square)
            a = Arrow(start=dot_pos, end=w.get_top(), color=TEAL, buff=0.1, stroke_width=3)
            connections.add(a)
        # Animation Sequence
        # 1. Show the Input Sequence (Tokens without order info)
        self.play(FadeIn(words), Write(word_indices), run_time=1.5)
        # 2. Visualize the Positional Encoding Function (No recurrence, just a function)
        self.play(Create(axes), Create(wave), run_time=2)
        # 3. Highlight the specific position values for these tokens
        self.play(FadeIn(dots), run_time=1)
        # 4. Inject the Position Information into the Embeddings
        self.play(*[GrowArrow(a) for a in connections], run_time=1.5)
        # 5. Result: Embeddings are now "Position-Aware" (Color change)
        # Clean up the scaffolding to leave the enhanced embeddings
        words_encoded = words.copy().set_color(TEAL).set_fill(TEAL, opacity=0.4)
        self.play(
            Transform(words, words_encoded),
            FadeOut(connections),
            FadeOut(dots),
            FadeOut(wave),
            FadeOut(axes),
            run_time=2
        )
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
