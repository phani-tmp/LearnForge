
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
        # 1. Setup Sentence
        # Words: "The", "bank", "of", "the", "river"
        words_text = ["The", "bank", "of", "the", "river"]
        words = VGroup(*[Text(w, font_size=42) for w in words_text])
        words.arrange(RIGHT, buff=0.7)
        words.move_to(DOWN * 1.5)
        # Display words initially
        self.play(FadeIn(words, shift=UP), run_time=1.0)
        # 2. Create Key Objects (Tags)
        # Narration: "Next, we have the Keys. Every word in the sequence..."
        keys_group = VGroup()
        for word in words:
            # Create the tag shape (Rounded Rectangle)
            tag = RoundedRectangle(
                corner_radius=0.15, 
                height=0.8, 
                width=1.0, 
                color=YELLOW
            )
            tag.set_fill(YELLOW, opacity=0.1) # Initially faint
            # Position tag above the word
            tag.next_to(word, UP, buff=1.2)
            # Label "Key" on the tag
            label = Text("Key", font_size=20, color=YELLOW)
            label.move_to(tag.get_center())
            # Connecting line (stem)
            stem = Line(
                start=word.get_top(), 
                end=tag.get_bottom(), 
                color=YELLOW, 
                stroke_width=2
            )
            # Group for animation
            # Structure: [Stem, Tag, Label]
            key_obj = VGroup(stem, tag, label)
            keys_group.add(key_obj)
        # Animate Keys appearing
        # Narration: "...including the current one, holds a Key vector."
        self.play(
            LaggedStart(
                *[GrowFromPoint(k, k[0].get_start()) for k in keys_group],
                lag_ratio=0.15
            ),
            run_time=4.0
        )
        # 3. Metaphor: File Labels
        # Narration: "These act like file labels or sticky notes..."
        # Transform to solid "sticky notes"
        self.play(
            *[k[1].animate.set_fill(opacity=1.0) for k in keys_group], # Fill tag
            *[k[2].animate.set_color(BLACK) for k in keys_group],      # Text to black
            run_time=3.0
        )
        # 4. Metaphor: Advertising Information
        # Narration: "...that advertise what kind of information that word offers."
        # Shimmer/Glow effect
        self.play(
            *[
                Wiggle(k[1], scale_value=1.2, rotation_angle=0.02 * TAU, n_wiggles=3)
                for k in keys_group
            ],
            run_time=4.0
        )
        # Final padding to reach ~12.932s
        self.wait(0.93)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 12.932
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
