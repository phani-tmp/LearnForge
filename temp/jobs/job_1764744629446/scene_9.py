
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("SLO 9: Multi-Head Attention: P", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Inner logic for Manim scene
        # Total duration: ~11 seconds
        # 1. Initial State: The Input Embedding
        # Represented as a long bar to visualize the full embedding dimension (d_model)
        input_vector = Rectangle(width=8, height=1.2, color=WHITE, fill_opacity=0.1)
        input_label = Text("Input Embedding", font_size=36).next_to(input_vector, UP)
        self.play(Create(input_vector), Write(input_label), run_time=1.5)
        # 2. Split into Heads (Subspaces)
        # Create 4 smaller segments to represent splitting into heads (d_k)
        colors = [BLUE, TEAL, GREEN, YELLOW]
        heads = VGroup(*[
            Rectangle(width=2, height=1.2, color=c, fill_opacity=0.6, stroke_width=2)
            for c in colors
        ]).arrange(RIGHT, buff=0).move_to(input_vector.get_center())
        # Transform the single vector into 4 segments to show the split
        self.play(
            ReplacementTransform(input_vector, heads),
            FadeOut(input_label),
            run_time=1.5
        )
        # Move them apart to show parallel processing
        # Arrange vertically to emphasize independent "tracks" or subspaces
        self.play(
            heads.animate.arrange(DOWN, buff=0.6),
            run_time=1.5
        )
        # 3. Parallel Focus Mechanism
        # Add labels and show activity
        head_labels = VGroup()
        for i, head in enumerate(heads):
            label = Text(f"Head {i+1}", font_size=24, color=colors[i])
            label.next_to(head, LEFT)
            head_labels.add(label)
        focus_text = Text("Parallel Focus", font_size=36).to_edge(UP)
        # Show labels and "processing" activity (width expansion + brightness)
        # This represents each head attending to different parts of the context
        self.play(
            Write(head_labels),
            Write(focus_text),
            heads.animate.stretch(1.4, 0).set_opacity(0.9), # Expand width, increase opacity
            run_time=1.5
        )
        # Retract (Processing done)
        self.play(
            heads.animate.stretch(1/1.4, 0).set_opacity(0.6),
            run_time=1.0
        )
        # 4. Concatenation
        # Merge back into a single sequence
        self.play(
            FadeOut(head_labels),
            FadeOut(focus_text),
            heads.animate.arrange(RIGHT, buff=0).move_to(ORIGIN),
            run_time=1.5
        )
        # 5. Final Output
        # A border representing the final linear projection/mixing of the concatenated heads
        output_border = Rectangle(width=8, height=1.2, color=WHITE, stroke_width=4).move_to(heads)
        output_label = Text("Multi-Head Output", font_size=36).next_to(output_border, UP)
        self.play(
            Create(output_border),
            Write(output_label),
            run_time=2.0
        )
        self.wait(0.5)
        
        # Dynamic Duration Hold
        # We wait for the specific audio duration passed by the engine
        self.wait(11.104)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
