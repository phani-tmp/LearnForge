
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
        # 1. Setup the sentence text
        # Creating words individually to manipulate 'bank' specifically
        w1 = Text("The", font_size=42)
        w2 = Text("bank", font_size=42, weight=BOLD)
        w3 = Text("of", font_size=42)
        w4 = Text("the", font_size=42)
        w5 = Text("river", font_size=42)
        # Group and arrange
        sentence = VGroup(w1, w2, w3, w4, w5).arrange(RIGHT, buff=0.35)
        sentence.shift(UP * 1.5) # Move up to leave room for the beam
        # 2. Animate appearance of the sentence
        self.play(Write(sentence), run_time=1.5)
        self.wait(0.5)
        # 3. Highlight 'bank' (The Query source)
        # "The bank of the river" -> 'bank' glows
        self.play(
            w2.animate.set_color(YELLOW).scale(1.2),
            run_time=1.0
        )
        # 4. Create the Searchlight/Query Beam
        # Anchor point is the bottom of the word 'bank'
        anchor_point = w2.get_bottom() + DOWN * 0.2
        # Create a sector to represent the "flashlight beam"
        # Pointing DOWN initially (-PI/2)
        beam_length = 3.5
        beam_angle = PI / 4
        beam = Sector(
            outer_radius=beam_length, 
            angle=beam_angle, 
            start_angle=-PI/2 - beam_angle/2,
            fill_color=BLUE, 
            fill_opacity=0.3,
            stroke_width=0
        )
        beam.move_arc_center_to(anchor_point)
        # Create the vector arrow inside the beam (The technical "Query Vector")
        q_arrow = Arrow(
            start=anchor_point, 
            end=anchor_point + DOWN * (beam_length - 0.5), 
            color=BLUE, 
            buff=0,
            stroke_width=6,
            max_tip_length_to_length_ratio=0.15
        )
        # Label for the vector
        q_label = Text("Query", font_size=24, color=BLUE)
        # Position label next to the arrow tip initially
        q_label.next_to(q_arrow.get_end(), RIGHT, buff=0.2)
        # Add a small question mark to emphasize "Asking a question"
        q_mark = Text("?", font_size=32, color=YELLOW)
        q_mark.next_to(q_label, RIGHT, buff=0.1)
        # Group everything for rotation
        searchlight_group = VGroup(beam, q_arrow, q_label, q_mark)
        # 5. Reveal the Query Mechanism
        # "First is the Query..."
        self.play(
            FadeIn(beam),
            GrowArrow(q_arrow),
            Write(q_label),
            FadeIn(q_mark),
            run_time=1.5
        )
        # 6. Scanning Animation (The Metaphor)
        # "Looking for relevant information..."
        # Sweep the beam towards 'river' (Right)
        self.play(
            Rotate(
                searchlight_group, 
                angle=PI/6, 
                about_point=anchor_point, 
                rate_func=smooth
            ),
            run_time=2.0
        )
        # Sweep back across to 'The' (Left)
        # Total rotation is -PI/6 (to center) + -PI/6 (to left) = -PI/3
        self.play(
            Rotate(
                searchlight_group, 
                angle=-PI/3, 
                about_point=anchor_point, 
                rate_func=linear
            ),
            run_time=2.0
        )
        # Return to center and pulse
        # "Clarify its own meaning."
        self.play(
            Rotate(
                searchlight_group, 
                angle=PI/6, 
                about_point=anchor_point, 
                rate_func=smooth
            ),
            run_time=1.5
        )
        # Final pulse to emphasize the connection
        self.play(
            beam.animate.set_fill(opacity=0.5),
            q_label.animate.scale(1.2),
            run_time=0.5
        )
        self.play(
            beam.animate.set_fill(opacity=0.3),
            q_label.animate.scale(1/1.2),
            run_time=0.5
        )
        # Hold for narration finish
        self.wait(0.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 10.988
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
