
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
        # Create the input vector representation (d_model)
        # Represented as a stack of rectangles to imply dimensions
        input_rects = [
            Rectangle(height=0.3, width=3.0, fill_color=GREY, fill_opacity=0.5, stroke_color=WHITE, stroke_width=1)
            for _ in range(8)
        ]
        input_vector = VGroup(*input_rects).arrange(DOWN, buff=0)
        input_vector.to_edge(UP, buff=1)
        input_label = Text("Input Vector (d_model)", font_size=24, color=GREY).next_to(input_vector, UP)
        # Create the Head boxes (The "Architecture")
        head_colors = [BLUE, GREEN, YELLOW]
        heads = VGroup()
        head_labels = VGroup()
        for i in range(3):
            box = Rectangle(height=3.5, width=2.5, color=head_colors[i], stroke_width=2)
            label = Text(f"Head {i+1}", font_size=20, color=head_colors[i]).next_to(box, UP)
            # Group box and label logically, but we add to flat VGroups for animation ease
            heads.add(box)
            head_labels.add(label)
        heads.arrange(RIGHT, buff=1.5).to_edge(DOWN, buff=1)
        # Re-align labels after arranging boxes
        for i, label in enumerate(head_labels):
            label.next_to(heads[i], UP)
        # Create the "projected" vectors (smaller width d_k)
        # These will sit inside the heads
        projected_vectors = VGroup()
        for i in range(3):
            # Thinner width, specific color for the "subspace"
            p_rects = [
                Rectangle(height=0.3, width=0.8, fill_color=head_colors[i], fill_opacity=0.8, stroke_color=WHITE, stroke_width=1)
                for _ in range(8)
            ]
            p_vec = VGroup(*p_rects).arrange(DOWN, buff=0)
            p_vec.move_to(heads[i].get_center())
            projected_vectors.add(p_vec)
        # Animation Sequence
        # 1. Setup Input (2s)
        self.play(
            FadeIn(input_vector),
            Write(input_label),
            run_time=1.5
        )
        self.wait(0.5)
        # 2. Reveal Architecture (Heads) (2s)
        self.play(
            Create(heads),
            Write(head_labels),
            run_time=1.5
        )
        # 3. Projection Process (4s)
        # Create copies of input to move downwards
        moving_copies = VGroup()
        for i in range(3):
            copy = input_vector.copy()
            moving_copies.add(copy)
        # Animate copies moving from Input position to Head positions
        self.play(
            *[
                moving_copies[i].animate.move_to(heads[i].get_center())
                for i in range(3)
            ],
            run_time=1.5
        )
        # Transform the wide vectors into the narrow projected vectors
        # This visualizes the matrix multiplication W_Q, W_K, W_V shrinking the dimension
        self.play(
            *[
                ReplacementTransform(moving_copies[i], projected_vectors[i])
                for i in range(3)
            ],
            run_time=1.5
        )
        # Text explaining the shrink
        shrink_text = Text("Projected Size (d_k)", font_size=20, color=WHITE)
        shrink_text.next_to(heads, DOWN)
        self.play(Write(shrink_text), run_time=1.0)
        # 4. Highlight different subspaces (3.9s)
        # Pulse the vectors to show they are now distinct representations
        self.play(
            projected_vectors[0].animate.set_stroke(width=3, color=WHITE),
            projected_vectors[1].animate.set_stroke(width=3, color=WHITE),
            projected_vectors[2].animate.set_stroke(width=3, color=WHITE),
            run_time=1.0
        )
        # Show "Aspects" text
        aspect_labels = VGroup(
            Text("Aspect A", font_size=16, color=BLUE).next_to(projected_vectors[0], DOWN, buff=0.1),
            Text("Aspect B", font_size=16, color=GREEN).next_to(projected_vectors[1], DOWN, buff=0.1),
            Text("Aspect C", font_size=16, color=YELLOW).next_to(projected_vectors[2], DOWN, buff=0.1)
        )
        self.play(
            FadeIn(aspect_labels),
            FadeOut(shrink_text),
            run_time=1.5
        )
        self.wait(1.4)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 11.9
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
