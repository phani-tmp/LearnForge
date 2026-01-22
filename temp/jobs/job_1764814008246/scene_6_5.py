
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
        # ---------------------------------------------------------
        # 1. SETUP & INITIALIZATION
        # ---------------------------------------------------------
        # Define Colors and Data
        COLOR_KEY = YELLOW
        COLOR_VALUE = BLUE
        COLOR_RIVER = TEAL
        COLOR_TEXT = WHITE
        words = ["bank", "of", "the", "river"]
        # Create the "Key" objects (Rectangles with labels)
        # These represent the "Labels on the books"
        keys_group = VGroup()
        for word in words:
            # The container tag
            tag = Rectangle(width=2.0, height=1.2, color=COLOR_KEY, fill_opacity=0.2)
            # The word (identity)
            word_text = Text(word, font_size=24, color=COLOR_TEXT)
            # The Label "Key"
            label = Text("Key", font_size=16, color=COLOR_KEY).next_to(tag, UP, buff=0.1)
            key_obj = VGroup(tag, word_text, label)
            keys_group.add(key_obj)
        keys_group.arrange(RIGHT, buff=0.5)
        # Create the "Value" objects (Circles/Orbs)
        # These represent the "Content/Story inside"
        values_group = VGroup()
        for i, word in enumerate(words):
            # The container orb
            orb = Circle(radius=0.75, color=COLOR_VALUE, fill_opacity=0.4)
            # Specific handling for 'river' to show it is distinct content
            if word == "river":
                orb.set_color(COLOR_RIVER)
                orb.set_fill(color=COLOR_RIVER, opacity=0.6)
                orb.scale(1.2) # Make it larger
                # Text represents the semantic content ("Story")
                content_text = Text("Story:\nRiver", font_size=20, color=COLOR_TEXT)
            else:
                # Generic values
                content_text = Text("Value", font_size=20, color=COLOR_TEXT)
            # Position alignment: Match the center of the corresponding Key tag
            # keys_group[i][0] is the rectangle of the i-th key
            orb.move_to(keys_group[i][0].get_center())
            content_text.move_to(orb.get_center())
            val_obj = VGroup(orb, content_text)
            values_group.add(val_obj)
        # ---------------------------------------------------------
        # 2. ANIMATION SEQUENCE
        # ---------------------------------------------------------
        # Initial State: Keys are visible
        self.add(keys_group)
        self.wait(0.5)
        # NARRATION: "Finally, there are the Values."
        # ACTION: Transform Keys (Rectangles) into Values (Orbs)
        # We use ReplacementTransform to simulate the tags "flipping" or morphing into orbs.
        self.play(
            ReplacementTransform(keys_group, values_group),
            run_time=2.0
        )
        self.wait(0.5)
        # NARRATION: "If the Key is the label on a book, the Value is the actual story inside."
        # ACTION: Highlight the metaphor. Dim the generic values, emphasize the 'river' value.
        river_value = values_group[3]
        # Create a VGroup for the other values to animate them together
        other_values = VGroup(*[values_group[i] for i in range(3)])
        self.play(
            other_values.animate.set_opacity(0.2),
            river_value.animate.scale(1.1).set_fill(opacity=0.8),
            run_time=3.0
        )
        # NARRATION: "We don't just want to know the label matches; we want to extract the actual content."
        # ACTION: Extract the 'river' content. Move it to the foreground/center.
        self.play(
            FadeOut(other_values),
            river_value.animate.move_to(ORIGIN).scale(1.3),
            run_time=2.0
        )
        # Final Effect: Energy pulse indicating extraction of content
        pulse = Circle(radius=1.0, color=YELLOW, stroke_width=4).move_to(ORIGIN)
        self.play(
            Create(pulse),
            river_value[0].animate.set_stroke(color=YELLOW, width=5), # river_value[0] is the orb circle
            run_time=0.5
        )
        self.play(
            pulse.animate.scale(2.5).set_opacity(0),
            river_value[0].animate.set_stroke(color=COLOR_RIVER, width=4),
            run_time=1.5
        )
        self.wait(2.0)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 12.188
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
