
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
        # 1. Setup Scene: Encoder (Left) and Decoder (Right)
                # Create Encoder tokens representing the input sequence "The cat sat ."
                encoder_texts = ["The", "cat", "sat", "."]
                encoder_group = VGroup()
                for txt in encoder_texts:
                    # Create a box for each token
                    box = Rectangle(height=1.0, width=1.5)
                    box.set_fill(BLUE, opacity=0.5)
                    box.set_stroke(BLUE, width=2)
                    # Create the text label
                    lbl = Text(txt, font_size=24, color=WHITE)
                    lbl.move_to(box.get_center())
                    # Group them
                    item = VGroup(box, lbl)
                    encoder_group.add(item)
                # Arrange Encoder stack on the left
                encoder_group.arrange(DOWN, buff=0.2).move_to(LEFT * 4)
                # Create Decoder box on the right
                decoder_box = Rectangle(height=1.5, width=1.5)
                decoder_box.set_fill(GREEN, opacity=0.5)
                decoder_box.set_stroke(GREEN, width=2)
                decoder_box.move_to(RIGHT * 3)
                decoder_lbl = Text("Decoder", font_size=24, color=WHITE).next_to(decoder_box, UP)
                # Animate Setup
                self.play(
                    FadeIn(encoder_group),
                    FadeIn(decoder_box),
                    Write(decoder_lbl),
                    run_time=2.0
                )
                # 2. Visualize Values: Show vectors associated with Encoder tokens
                # Narration: "Finally, based on those matches, it pulls the corresponding Values..."
                # We simulate attention weights: "cat" (index 1) and "sat" (index 2) have high weights
                weights = [0.3, 1.0, 0.9, 0.3]
                value_arrows = VGroup()
                for item, w in zip(encoder_group, weights):
                    arrow = Arrow(start=LEFT, end=RIGHT, buff=0)
                    arrow.set_length(1.2)
                    # Visual encoding of weight: Thicker & Yellow = High attention
                    if w > 0.5:
                        arrow.set_color(YELLOW)
                        arrow.set_stroke(width=10) # Thick
                        arrow.set_opacity(1.0)
                    else:
                        arrow.set_color(GREY)
                        arrow.set_stroke(width=3)  # Thin
                        arrow.set_opacity(0.5)
                    arrow.next_to(item, RIGHT, buff=0.1)
                    value_arrows.add(arrow)
                value_label = Text("Values", font_size=20, color=YELLOW).next_to(value_arrows, UP)
                self.play(
                    LaggedStart(*[GrowArrow(a) for a in value_arrows], lag_ratio=0.1),
                    FadeIn(value_label),
                    run_time=2.5
                )
                self.wait(0.5)
                # 3. Merge Values into Context Vector
                # Narration: "...attend to all positions in the input sequence simultaneously..."
                # Create the resulting Context Vector (Weighted Sum)
                context_vector = Arrow(start=LEFT, end=RIGHT, buff=0)
                context_vector.set_length(2.5)
                context_vector.set_color(YELLOW)
                context_vector.set_stroke(width=14) # Very thick to show combined information
                context_vector.next_to(decoder_box, LEFT, buff=0.1)
                context_label = Text("Context", font_size=20, color=YELLOW).next_to(context_vector, UP)
                # Animate the flow and merger of individual values into one context vector
                self.play(
                    ReplacementTransform(value_arrows, context_vector),
                    ReplacementTransform(value_label, context_label),
                    run_time=2.5
                )
                # 4. Generate Output
                # Narration: "...to generate the correct next word."
                # Context vector is absorbed into the Decoder
                self.play(
                    FadeOut(context_vector),
                    FadeOut(context_label),
                    decoder_box.animate.set_fill(YELLOW, opacity=0.8), # Flash to indicate processing
                    run_time=1.0
                )
                # Decoder produces the output word
                # "chat" is French for "cat", implying a translation task related to the input
                output_word = Text("chat", font_size=36, color=WHITE)
                output_word.next_to(decoder_box, RIGHT, buff=1.0)
                arrow_out = Arrow(decoder_box.get_right(), output_word.get_left(), buff=0.1, color=GREEN)
                self.play(
                    decoder_box.animate.set_fill(GREEN, opacity=0.5), # Return to normal color
                    GrowArrow(arrow_out),
                    Write(output_word),
                    run_time=2.5
                )
                self.wait(2.0)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 13.028
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
