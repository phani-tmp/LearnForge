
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
        # Create the Word Embedding Vector (Blue Block)
        # Representing a vector as a vertical stack of rectangles
        emb_cells = VGroup(*[
            Rectangle(width=1.0, height=0.5).set_fill(BLUE, opacity=0.6).set_stroke(WHITE, 1) 
            for _ in range(8)
        ]).arrange(DOWN, buff=0)
        emb_label = Text("Word Embedding", font_size=24, color=BLUE).next_to(emb_cells, DOWN)
        emb_group = VGroup(emb_cells, emb_label).move_to(LEFT * 3)
        # Create the Positional Encoding Vector (Yellow Block)
        # We vary the opacity slightly to imply the sinusoidal pattern mentioned in the narration
        pe_cells = VGroup()
        for i in range(8):
            # Create a pattern: lighter at ends, darker in middle, or alternating
            opacity_val = 0.4 + 0.4 * ((i % 3) / 2) 
            rect = Rectangle(width=1.0, height=0.5).set_fill(YELLOW, opacity=opacity_val).set_stroke(WHITE, 1)
            pe_cells.add(rect)
        pe_cells.arrange(DOWN, buff=0)
        pe_label = Text("Positional Encoding", font_size=24, color=YELLOW).next_to(pe_cells, DOWN)
        pe_timestamp = Text("t = 1", font_size=28, color=YELLOW).next_to(pe_cells, UP, buff=0.2)
        pe_group = VGroup(pe_cells, pe_label, pe_timestamp).move_to(RIGHT * 3)
        # Create the Final Input Vector (Green Block - Merged)
        final_cells = VGroup(*[
            Rectangle(width=1.0, height=0.5).set_fill(GREEN, opacity=0.7).set_stroke(WHITE, 1) 
            for _ in range(8)
        ]).arrange(DOWN, buff=0)
        final_label = Text("Input Representation", font_size=24, color=GREEN).next_to(final_cells, DOWN)
        final_group = VGroup(final_cells, final_label).move_to(ORIGIN)
        # Animation Sequence (Total ~14s)
        # 1. Show Word Embedding (0s - 3s)
        # Narration: "To fix this, we inject order..."
        self.play(FadeIn(emb_group, shift=UP), run_time=1.5)
        self.wait(1.5)
        # 2. Show Positional Encoding sliding in (3s - 7s)
        # Narration: "...by adding a 'Positional Encoding' vector to each word's embedding."
        self.play(FadeIn(pe_group, shift=LEFT), run_time=2.0)
        self.wait(2.0)
        # 3. Animate the Addition (7s - 10s)
        # Prepare for merger: Move vectors closer
        plus_sign = Text("+", font_size=48).move_to(ORIGIN)
        self.play(
            emb_group.animate.move_to(LEFT * 1.5),
            pe_group.animate.move_to(RIGHT * 1.5),
            FadeIn(plus_sign),
            run_time=1.5
        )
        self.wait(1.5)
        # 4. Merge into Final Vector (10s - 14s)
        # Narration: "This mathematical timestamp allows the model to distinguish..."
        # We transform everything into the final green vector
        self.play(
            ReplacementTransform(VGroup(emb_group, pe_group, plus_sign), final_group),
            run_time=2.0
        )
        # Highlight the result to emphasize "distinguish"
        self.play(final_cells.animate.set_stroke(width=3).set_fill(opacity=0.9), run_time=1.0)
        self.wait(1.06)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 14.06
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
