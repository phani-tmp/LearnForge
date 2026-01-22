
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("SLO 5: Positional Encodings: I", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Create Axes for the frequency waves
        axes = Axes(
            x_range=[0, 4.5], 
            y_range=[-1.2, 1.2],
            x_length=8, 
            y_length=2.5,
            axis_config={"include_tip": False, "include_numbers": False}
        ).shift(DOWN * 1.5)
        # Create two sine waves representing different dimensions/frequencies
        # High frequency (Blue) and Low frequency (Teal)
        wave_high = axes.plot(lambda x: np.sin(3 * x), color=BLUE, stroke_width=3)
        wave_low = axes.plot(lambda x: np.sin(1 * x), color=TEAL, stroke_width=3)
        # Define positions (indices) we want to encode
        positions = [0.8, 2.25, 3.7] # x-values on the axes
        pos_labels = ["0", "1", "2"]
        # Create Token Embeddings (Squares) aligned above these positions
        tokens = VGroup()
        labels = VGroup()
        for i, x in enumerate(positions):
            # Position token high above the corresponding x value on axes
            token_center = axes.c2p(x, 3.5) # y=3.5 in axes coords puts it near top of screen
            # The Token
            sq = Square(side_length=1.2, color=WHITE, stroke_width=2)
            sq.move_to(token_center)
            tokens.add(sq)
            # The Label
            lbl = Text(f"Pos {pos_labels[i]}", font_size=24).next_to(sq, UP, buff=0.1)
            labels.add(lbl)
        # Animation 1: Setup - Show Tokens and Waves
        self.play(
            FadeIn(tokens, shift=DOWN),
            Write(labels),
            Create(axes),
            Create(wave_high),
            Create(wave_low),
            run_time=2
        )
        # Animation 2: Sampling - Show intersections
        dots = VGroup()
        connectors = VGroup()
        encodings = VGroup()
        for i, x in enumerate(positions):
            # Calculate points on waves
            p_high = axes.c2p(x, np.sin(3 * x))
            p_low = axes.c2p(x, np.sin(1 * x))
            # Visual dots
            d1 = Dot(p_high, color=BLUE)
            d2 = Dot(p_low, color=TEAL)
            dots.add(d1, d2)
            # Lines connecting axis to token
            line = Line(
                start=axes.c2p(x, -1.2), 
                end=tokens[i].get_bottom(), 
                color=GREY, 
                stroke_opacity=0.3
            )
            connectors.add(line)
            # The resulting encoding vector (visualized as colored bars)
            bar_high = Rectangle(width=1.0, height=0.2, color=BLUE, fill_opacity=0.8, stroke_width=0)
            bar_low = Rectangle(width=1.0, height=0.2, color=TEAL, fill_opacity=0.8, stroke_width=0)
            # Stack bars to form the "vector"
            vec = VGroup(bar_high, bar_low).arrange(DOWN, buff=0.1)
            vec.move_to(tokens[i].get_center())
            encodings.add(vec)
        self.play(
            Create(connectors),
            FadeIn(dots, scale=0.5),
            run_time=1.5
        )
        # Animation 3: Injection - Move values into tokens
        # Transform the dots on the waves into the bars inside the tokens
        self.play(
            ReplacementTransform(dots, encodings),
            FadeOut(connectors),
            run_time=2
        )
        # Animation 4: Result - Highlight the "Injected" state
        # Tokens glow to show they now hold position info
        self.play(
            tokens.animate.set_stroke(YELLOW, width=4),
            encodings.animate.set_opacity(1),
            FadeOut(axes), FadeOut(wave_high), FadeOut(wave_low),
            run_time=1.5
        )
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
