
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
        # Create the head output matrices
        # We represent 4 heads, each producing a matrix (sequence_length x head_dim)
        # Colors: BLUE, GREEN, YELLOW, TEAL
        colors = [BLUE, GREEN, YELLOW, TEAL]
        heads_count = 4
        rows = 6  # Represents sequence length
        cols = 2  # Represents head dimension
        sq_size = 0.4
        # Container for all head matrices
        head_outputs = VGroup()
        # Construct matrices
        for i in range(heads_count):
            matrix_group = VGroup()
            for r in range(rows):
                for c in range(cols):
                    # Create individual cell
                    cell = Square(side_length=sq_size)
                    cell.set_fill(colors[i], opacity=0.8)
                    cell.set_stroke(WHITE, width=1)
                    # Position in grid
                    cell.move_to(RIGHT * c * sq_size + DOWN * r * sq_size)
                    matrix_group.add(cell)
            # Center the matrix locally so we can arrange them later
            matrix_group.move_to(ORIGIN)
            head_outputs.add(matrix_group)
        # Initial State: Spread out horizontally
        # Narration: "Once the parallel heads finish..."
        head_outputs.arrange(RIGHT, buff=2.5)
        head_outputs.move_to(ORIGIN)
        # Add simple labels above each head
        labels = VGroup()
        for i in range(heads_count):
            lbl = Text(f"Head {i+1}", font_size=24, color=GREY_A)
            lbl.next_to(head_outputs[i], UP, buff=0.3)
            labels.add(lbl)
        # ANIMATION 1: Introduce the separated outputs
        self.play(
            FadeIn(head_outputs, shift=UP),
            FadeIn(labels, shift=UP),
            run_time=2.0
        )
        # ANIMATION 2: Move together (Concatenation)
        # Narration: "...their outputs are concatenated."
        # We create a target state where buffer is 0 (side-by-side)
        target_outputs = head_outputs.copy()
        target_outputs.arrange(RIGHT, buff=0)
        target_outputs.move_to(ORIGIN)
        # Calculate target positions for labels to follow
        target_labels = labels.copy()
        for i in range(heads_count):
            target_labels[i].next_to(target_outputs[i], UP, buff=0.3)
        self.play(
            Transform(head_outputs, target_outputs),
            Transform(labels, target_labels),
            run_time=3.0,
            rate_func=smooth
        )
        # ANIMATION 3: Labeling the operation
        # Narration: "We stitch these independent results back together..."
        # Create a brace under the now unified block
        total_width_rect = Rectangle(
            width=target_outputs.width, 
            height=target_outputs.height
        ).move_to(head_outputs)
        brace = Brace(total_width_rect, DOWN)
        text_concat = Text("Concatenation", font_size=32).next_to(brace, DOWN)
        self.play(
            Create(brace),
            Write(text_concat),
            run_time=2.0
        )
        # ANIMATION 4: Unify into one representation
        # Narration: "...side-by-side, to form a single, combined representation."
        # Create a thick border to show they are now one object
        unified_border = Rectangle(
            width=target_outputs.width + 0.1,
            height=target_outputs.height + 0.1,
            color=WHITE,
            stroke_width=4
        ).move_to(head_outputs)
        # Update text to reflect the result
        text_result = Text("Combined Representation", font_size=32, color=YELLOW)
        text_result.next_to(brace, DOWN)
        self.play(
            Create(unified_border),
            FadeOut(labels),
            ReplacementTransform(text_concat, text_result),
            run_time=2.5
        )
        # Hold for final narration
        self.wait(1.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 11.06
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
