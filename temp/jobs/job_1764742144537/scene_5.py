
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("SLO 5: Positional Encodings: I", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # 1. Setup: Word Embeddings (Blue Blocks)
        # Representing a sequence of 6 words
        num_tokens = 6
        spacing = 1.2
        # Create the row of embedding vectors (visualized as blocks)
        embeddings = VGroup(*[
            Square(side_length=0.8).set_fill(BLUE, opacity=0.8).set_stroke(WHITE, 1)
            for _ in range(num_tokens)
        ])
        embeddings.arrange(RIGHT, buff=0.4)
        embeddings.shift(UP * 1.5)
        emb_label = Text("Word Embeddings", font_size=24, color=BLUE).next_to(embeddings, UP)
        # 2. The Positional Signal (Sine Wave)
        # Draw a sine wave below the embeddings
        axes = Axes(
            x_range=[0, num_tokens, 1],
            y_range=[-1.5, 1.5, 1],
            x_length=num_tokens * spacing,
            y_length=2,
            axis_config={"include_tip": False, "stroke_opacity": 0} # Invisible axes
        ).next_to(embeddings, DOWN, buff=1.5)
        # The sine curve: sin(x)
        sine_curve = axes.plot(lambda x: np.sin(x * 1.5), color=YELLOW)
        pe_label = Text("Positional Signal (Sine)", font_size=24, color=YELLOW).next_to(sine_curve, DOWN)
        # 3. Sampled Positional Encodings (Yellow Blocks)
        # These correspond to the discrete positions
        pe_blocks = VGroup()
        for i in range(num_tokens):
            # Calculate value based on sine curve at center of block
            x_val = i + 0.5 
            sine_val = np.sin(x_val * 1.5)
            # Map sine (-1 to 1) to opacity (0.3 to 1.0) for visualization
            opacity = 0.3 + 0.7 * ((sine_val + 1) / 2)
            block = Square(side_length=0.8).set_fill(YELLOW, opacity=opacity).set_stroke(YELLOW, 1)
            # Align horizontally with the corresponding embedding
            block.move_to(embeddings[i].get_center())
            # Move down to align with the curve vertically (roughly)
            block.move_to([block.get_center()[0], axes.c2p(0, 0)[1], 0])
            pe_blocks.add(block)
        # Animation Sequence
        # A. Show Embeddings
        self.play(
            FadeIn(embeddings, shift=DOWN),
            Write(emb_label),
            run_time=1.0
        )
        # B. Show the mechanism of Positional Encoding (Wave -> Discrete)
        self.play(
            Create(sine_curve),
            Write(pe_label),
            run_time=1.5
        )
        self.play(FadeIn(pe_blocks, scale=0.5), run_time=1.0)
        # C. The "Injection" (Addition)
        # Move PE blocks up into Embeddings
        # Embeddings turn TEAL to show they now contain both info
        final_color = TEAL
        self.play(
            pe_blocks.animate.move_to(embeddings.get_center()),
            FadeOut(sine_curve),
            FadeOut(pe_label),
            run_time=1.5
        )
        # Merge effect: Fade out PE blocks while changing Embedding color
        self.play(
            FadeOut(pe_blocks),
            embeddings.animate.set_fill(final_color, opacity=1).set_stroke(TEAL_E, 2),
            Transform(emb_label, Text("Contextualized Sequence", font_size=24, color=TEAL).move_to(emb_label.get_center())),
            run_time=1.0
        )
        # Hold briefly
        self.wait(1)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
