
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
        # Create the words as individual Text objects to manipulate them separately
        word1 = Text("The", font_size=48, color=BLUE)
        word2 = Text("dog", font_size=48, color=BLUE)
        word3 = Text("bit", font_size=48, color=BLUE)
        word4 = Text("the", font_size=48, color=BLUE)
        word5 = Text("man", font_size=48, color=BLUE)
        # Group them to arrange as a sentence initially
        sentence_group = VGroup(word1, word2, word3, word4, word5)
        sentence_group.arrange(RIGHT, buff=0.35)
        sentence_group.move_to(ORIGIN)
        # Create a visual container for the "Sequence" concept (a line under the words)
        # This reinforces the idea of linear order
        sequence_line = Line(
            start=sentence_group.get_left() + DOWN * 0.5,
            end=sentence_group.get_right() + DOWN * 0.5,
            color=GREY
        )
        sequence_label = Text("Sequential Input", font_size=24, color=GREY).next_to(sequence_line, DOWN)
        # 1. Show the ordered sentence (Time: 0s - 4s)
        # Narration: "Unlike Recurrent Neural Networks that process words sequentially..."
        self.play(
            Write(sentence_group),
            Create(sequence_line),
            FadeIn(sequence_label),
            run_time=2.5
        )
        self.wait(1.5)
        # 2. Animate words floating apart (Time: 4s - 10s)
        # Narration: "...the Transformer sees the entire sentence at once."
        # We remove the "Sequence" indicators to show loss of structure
        self.play(
            FadeOut(sequence_line),
            FadeOut(sequence_label),
            run_time=1
        )
        # Move words to random positions to simulate a "bag of words" / cloud
        # Using .animate to move them simultaneously but independently
        self.play(
            word1.animate.move_to(UP * 2 + LEFT * 4).rotate(0.2),
            word2.animate.move_to(DOWN * 2 + RIGHT * 3).rotate(-0.3),
            word3.animate.move_to(UP * 2.5 + RIGHT * 1).rotate(0.1),
            word4.animate.move_to(DOWN * 1.5 + LEFT * 2).rotate(-0.2),
            word5.animate.move_to(UP * 0.5 + RIGHT * 4).rotate(0.4),
            run_time=3.5,
            rate_func=smooth
        )
        self.wait(1.5)
        # 3. Display the "No Sequence Info" Alert (Time: 10s - 15s)
        # Narration: "However, this parallel processing creates a problem: the model has no inherent way to know the order of the words."
        # Create the alert graphic
        alert_circle = Circle(radius=1.2, color=RED, fill_opacity=0.8, fill_color=BLACK)
        question_mark = Text("?", font_size=96, color=RED)
        alert_msg = Text("Order Lost", font_size=36, color=RED).next_to(alert_circle, DOWN)
        alert_sub = Text("No Position Info", font_size=24, color=WHITE).next_to(alert_msg, DOWN)
        alert_group = VGroup(alert_circle, question_mark, alert_msg, alert_sub)
        alert_group.move_to(ORIGIN)
        # Pulse the alert to draw attention
        self.play(
            FadeIn(alert_group, shift=UP),
            run_time=1.5
        )
        # Slight movement of the "cloud" words in background to emphasize they are unanchored
        self.play(
            word1.animate.shift(UP * 0.2),
            word2.animate.shift(DOWN * 0.2),
            word3.animate.shift(LEFT * 0.2),
            word4.animate.shift(RIGHT * 0.2),
            word5.animate.shift(UP * 0.1),
            alert_group.animate.scale(1.1),
            run_time=3.4
        )
        # Total estimated runtime: ~14.9s
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 14.924
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
