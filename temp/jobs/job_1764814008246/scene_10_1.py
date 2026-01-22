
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
        # 1. Setup the visual elements
        # The Input Stream (White Beam)
        input_beam = Rectangle(
            width=5, 
            height=1.2, 
            fill_color=WHITE, 
            fill_opacity=0.2, 
            stroke_width=0
        )
        input_beam.move_to(LEFT * 4.5) # Start off-screen or edge
        input_label = Text("Input (Q, K, V)", font_size=24, color=WHITE)
        input_label.next_to(input_beam, UP)
        # The "Prism" / Projection Layer (The mechanism of splitting)
        projection_lens = RoundedRectangle(
            height=4, 
            width=0.4, 
            corner_radius=0.1, 
            color=GREY_A, 
            fill_opacity=0.5
        )
        projection_lens.move_to(LEFT * 1)
        lens_label = Text("Linear Projections", font_size=28, color=GREY_A)
        lens_label.next_to(projection_lens, UP, buff=0.5)
        # The Output Streams (Split Colored Beams)
        # Using 4 heads to represent the split
        head_colors = [BLUE, TEAL, GREEN, YELLOW]
        output_beams = VGroup()
        beam_labels = VGroup()
        for i, color in enumerate(head_colors):
            # Create the beam
            beam = Rectangle(
                width=5, 
                height=0.25, 
                fill_color=color, 
                fill_opacity=0.8, 
                stroke_width=0
            )
            # Position visually to look like they diverge from the lens
            y_pos = 1.2 - (i * 0.8) # Spread vertically
            beam.move_to(RIGHT * 2.5 + UP * y_pos) # Center of the beam
            # Align left edge to the lens
            beam.align_to(projection_lens, LEFT)
            # Shift slightly right so it doesn't overlap the lens center perfectly
            beam.shift(RIGHT * 0.2)
            output_beams.add(beam)
            # Simple labels for the heads
            h_label = Text(f"Head {i+1}", font_size=16, color=color)
            h_label.next_to(beam, RIGHT)
            beam_labels.add(h_label)
        # 2. Animation Sequence
        # Narration: "Instead of performing a single attention function..."
        # Action: Show the input beam flowing into the center
        self.play(
            FadeIn(input_beam, shift=RIGHT),
            Write(input_label),
            run_time=2.0
        )
        # Narration: "...the Transformer splits its focus."
        # Action: Introduce the lens (projection matrix placeholder)
        self.play(
            Create(projection_lens),
            FadeIn(lens_label, shift=DOWN),
            run_time=1.5
        )
        # Narration: "It projects the queries, keys, and values multiple times..."
        # Action: The white beam hits the lens and 'splits' into colored beams
        # We animate the colored beams growing from the lens to the right
        self.play(
            LaggedStart(
                *[GrowFromEdge(beam, LEFT) for beam in output_beams],
                lag_ratio=0.1
            ),
            run_time=3.0
        )
        # Narration: "...with different, learned linear projections."
        # Action: Highlight the distinct nature of the beams and label them
        self.play(
            FadeIn(beam_labels, shift=LEFT),
            # Subtle pulse effect on the lens to indicate processing
            projection_lens.animate.set_stroke(color=WHITE, width=4).set_fill(opacity=0.8),
            run_time=2.0
        )
        # Return lens to normal and emphasize the parallel nature
        self.play(
            projection_lens.animate.set_stroke(color=GREY_A, width=2).set_fill(opacity=0.5),
            output_beams.animate.arrange(DOWN, center=False, aligned_edge=LEFT, buff=0.5).next_to(projection_lens, RIGHT),
            beam_labels.animate.arrange(DOWN, center=False, aligned_edge=LEFT, buff=0.65).next_to(output_beams, RIGHT, buff=0.2),
            run_time=2.5
        )
        # Final hold to fill time
        self.wait(1.212)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 12.212
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
