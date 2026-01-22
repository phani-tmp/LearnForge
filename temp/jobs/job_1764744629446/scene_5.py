
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("SLO 5: Positional Encodings: I", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # SLO 5: Positional Encodings: Injecting Order into Non-Sequential Models
        # Duration: ~13.24 seconds
        # Style: 3Blue1Brown (Geometric, Show Don't Tell)
        # 1. Setup the "Words" (Embeddings) as blocks
        # 2. Visualize the "No Order" problem (they are just parallel blocks)
        # 3. Visualize the "Positional Encoding" (Sine wave signal)
        # 4. Inject the signal into the blocks
        # --- Visual Elements ---
        word_color = BLUE
        pos_color = YELLOW
        final_color = TEAL
        text_color = WHITE
        # Create the Word Embeddings (Blue Squares)
        # Using generic words to represent tokens
        word_texts = ["AI", "IS", "ART"]
        words = VGroup()
        for i, txt in enumerate(word_texts):
            box = Square(side_length=1.5, color=word_color, fill_opacity=0.5)
            label = Text(txt, font_size=36, color=text_color)
            # Group box and text
            word_group = VGroup(box, label)
            # Position horizontally
            word_group.move_to(RIGHT * (i - 1) * 2.5 + UP * 1.5)
            words.add(word_group)
        # Title
        title = Text("Non-Sequential Input", font_size=36).to_edge(UP)
        # --- Animation Sequence ---
        # 0s - 3s: Introduce the words and the problem
        self.play(FadeIn(title), run_time=0.5)
        self.play(
            LaggedStart(*[GrowFromCenter(w) for w in words], lag_ratio=0.2),
            run_time=2.0
        )
        # 3s - 7s: Generate the Positional Signal (Sine Wave visual)
        # Create axes to plot the wave
        axes = Axes(
            x_range=[-0.5, 3.5, 1],
            y_range=[-1.5, 1.5, 1],
            x_length=8,
            y_length=2,
            axis_config={"include_tip": False, "color": GREY}
        ).move_to(DOWN * 1.5)
        # Create the wave using Lines (approximating sin(x))
        # We simulate a wave: sin(x * frequency)
        wave_points = []
        num_segments = 50
        for i in range(num_segments + 1):
            x_val = -0.5 + (4.0 / num_segments) * i
            y_val = np.sin(x_val * 2.0) # Arbitrary frequency for visual look
            wave_points.append(axes.c2p(x_val, y_val))
        wave_lines = VGroup()
        for i in range(len(wave_points) - 1):
            l = Line(wave_points[i], wave_points[i+1], color=pos_color, stroke_width=3)
            wave_lines.add(l)
        # Create indices labels (0, 1, 2)
        indices = VGroup()
        pos_vectors = VGroup() # The vertical bars representing PE
        for i in range(3):
            # Index number
            idx = Text(str(i), font_size=24, color=GREY).next_to(axes.c2p(i, -1.5), DOWN)
            indices.add(idx)
            # Calculate height based on the wave at integer x
            y_height = np.sin(i * 2.0)
            # Create a vector (arrow/line) from axis to wave
            # We represent the encoding as a yellow bar
            bar = Rectangle(
                width=0.4, 
                height=abs(y_height) + 0.2, # Minimum height for visibility
                color=pos_color, 
                fill_opacity=0.8,
                stroke_width=0
            )
            # Position bar at the x-coordinate on the axis
            bar_pos = axes.c2p(i, 0)
            bar.move_to(bar_pos, aligned_edge=DOWN if y_height >= 0 else UP)
            pos_vectors.add(bar)
        self.play(Create(axes), Write(indices), run_time=1.5)
        self.play(Create(wave_lines), run_time=1.5)
        # 7s - 10s: Sample the position vectors
        self.play(
            LaggedStart(*[FadeIn(p, shift=UP*0.2) for p in pos_vectors], lag_ratio=0.2),
            run_time=1.5
        )
        # 10s - 13.24s: Inject (Add) vectors to words
        # Move bars up to the centers of the words
        anims = []
        for i in range(3):
            # Target position is center of the corresponding word box
            target = words[i][0].get_center()
            anims.append(pos_vectors[i].animate.move_to(target).scale(0.5))
        self.play(*anims, run_time=1.5)
        # Flash/Transform words to show they are now "Encoded"
        # Change color to Teal and add a small "+" symbol or just change border
        new_words = VGroup()
        for i in range(3):
            box = words[i][0].copy()
            box.set_color(final_color)
            box.set_fill(final_color, opacity=0.3)
            new_words.add(box)
        final_text = Text("Position Order Injected", font_size=36, color=final_color).to_edge(UP)
        self.play(
            Transform(title, final_text),
            *[Transform(words[i][0], new_words[i]) for i in range(3)],
            FadeOut(pos_vectors), # They merge "into" the box
            FadeOut(wave_lines),
            FadeOut(axes),
            FadeOut(indices),
            run_time=1.5
        )
        self.wait(0.24)
        
        # Dynamic Duration Hold
        # We wait for the specific audio duration passed by the engine
        self.wait(13.24)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
